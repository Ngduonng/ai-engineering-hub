import asyncio
import os
import traceback

from llama_index.core import Settings
from llama_index.core.agent.workflow import FunctionAgent, ToolCall, ToolCallResult
from llama_index.core.workflow import Context
from llama_index.llms.ollama import Ollama
from llama_index.tools.mcp import BasicMCPClient, McpToolSpec

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434").rstrip("/")
MODEL_NAME = os.getenv("OLLAMA_MODEL", "qwen3:8b")
MCP_SERVER_URL = os.getenv("MCP_SERVER_URL", "http://127.0.0.1:8000/sse")

SYSTEM_PROMPT = """\
You are a helpful AI assistant connected to an SQLite database via MCP tools (`add_data`, `read_data`).

- For greetings or general questions about what you can do, reply directly and concisely without calling database tools.
- When the user asks to add, query, search, or list records, call `add_data` or `read_data` following the SQL format in their docstrings.
"""


def build_llm() -> Ollama:
    """Khởi tạo LLM Ollama trỏ tới `OLLAMA_HOST` (Colab hoặc local)."""
    llm = Ollama(
        model=MODEL_NAME,
        base_url=OLLAMA_HOST,
        request_timeout=300.0,
    )
    Settings.llm = llm
    return llm


async def get_agent(mcp_tool_spec: McpToolSpec, llm: Ollama) -> FunctionAgent:
    """Lấy danh sách tool từ MCP Server và tạo FunctionAgent."""
    tools = await mcp_tool_spec.to_tool_list_async()
    print(f"Đã kết nối MCP Server ({MCP_SERVER_URL}) - số tool khả dụng: {len(tools)}")
    for t in tools:
        print(f"  - {t.metadata.name}")

    return FunctionAgent(
        name="Agent",
        description="An agent that can work with Our Database software.",
        tools=tools,
        llm=llm,
        system_prompt=SYSTEM_PROMPT,
    )


async def handle_user_message(
    message_content: str,
    agent: FunctionAgent,
    agent_context: Context,
    verbose: bool = True,
) -> str:
    """Gửi truy vấn cho Agent, in quá trình gọi MCP tool và trả kết quả cuối."""
    handler = agent.run(message_content, ctx=agent_context)
    async for event in handler.stream_events():
        if verbose and isinstance(event, ToolCall):
            print(f"[MCP ToolCall] {event.tool_name}({event.tool_kwargs})")
        elif verbose and isinstance(event, ToolCallResult):
            print(f"[MCP ToolResult] {event.tool_name} -> {event.tool_output}")

    response = await handler
    return str(response)


async def run_chat_loop() -> None:
    """Vòng lặp chat tương tác với SQLite MCP Server qua Ollama."""
    llm = build_llm()
    print(f"Đang dùng Ollama model `{MODEL_NAME}` tại `{OLLAMA_HOST}`")

    mcp_client = BasicMCPClient(MCP_SERVER_URL)
    mcp_tool_spec = McpToolSpec(client=mcp_client)

    try:
        agent = await get_agent(mcp_tool_spec, llm)
    except Exception as exc:
        print(
            f"\nKhông kết nối được tới MCP Server tại {MCP_SERVER_URL}: {exc}\n"
            "Hãy chắc chắn bạn đã chạy Terminal 1 trước:\n"
            "  uv run server.py --server_type=sse"
        )
        return

    agent_context = Context(agent)
    print("\nGõ câu hỏi (hoặc `reset` để làm mới ngữ cảnh, `exit` để thoát).\n")

    while True:
        try:
            user_input = input("User: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nĐã thoát.")
            break

        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit"}:
            break
        if user_input.lower() == "reset":
            agent_context = Context(agent)
            print("Đã làm mới ngữ cảnh hội thoại của Agent.\n")
            continue

        try:
            reply = await handle_user_message(user_input, agent, agent_context, verbose=True)
            print(f"Agent: {reply}\n")
        except Exception as exc:
            cause = exc.__cause__ or exc
            print(f"Lỗi khi gọi Agent/Ollama ({type(cause).__name__}): {exc!r}")
            traceback.print_exception(type(cause), cause, cause.__traceback__)
            print()


if __name__ == "__main__":
    asyncio.run(run_chat_loop())
