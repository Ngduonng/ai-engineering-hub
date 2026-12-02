from contextlib import AsyncExitStack
import os

import chainlit as cl
from ollama import AsyncClient

MODEL_NAME = os.getenv("OLLAMA_MODEL", "deepseek-r1")
client = AsyncClient()  # Tự động đọc biến môi trường OLLAMA_HOST


def _trailing_tag_prefix_len(text: str, tag: str) -> int:
    """Trả về độ dài tiền tố chưa hoàn chỉnh của `tag` nằm ở cuối `text`."""
    max_k = min(len(text), len(tag) - 1)
    for k in range(max_k, 0, -1):
        if text.endswith(tag[:k]):
            return k
    return 0


class ThinkTagSplitter:
    """Tách luồng text chứa `<think>...</think>` thành phần suy luận và phần trả lời."""

    def __init__(self) -> None:
        self.in_think = False
        self._buf = ""

    def feed(self, text: str) -> tuple[str, str]:
        self._buf += text
        thoughts: list[str] = []
        answers: list[str] = []

        while self._buf:
            tag = "</think>" if self.in_think else "<think>"
            idx = self._buf.find(tag)
            if idx != -1:
                before = self._buf[:idx]
                if before:
                    (thoughts if self.in_think else answers).append(before)
                self._buf = self._buf[idx + len(tag) :]
                self.in_think = not self.in_think
                continue

            hold = _trailing_tag_prefix_len(self._buf, tag)
            emit_len = len(self._buf) - hold
            if emit_len > 0:
                piece = self._buf[:emit_len]
                (thoughts if self.in_think else answers).append(piece)
                self._buf = self._buf[emit_len:]
            break

        return "".join(thoughts), "".join(answers)

    def flush(self) -> tuple[str, str]:
        if not self._buf:
            return "", ""
        rest = self._buf
        self._buf = ""
        return (rest, "") if self.in_think else ("", rest)


@cl.on_chat_start
async def start_chat():
    """Khởi tạo bộ nhớ hội thoại cho phiên chat mới."""
    cl.user_session.set(
        "interaction",
        [{"role": "system", "content": "You are a helpful assistant."}],
    )
    await cl.Message(
        content=(
            f"Xin chào! Mình là trợ lý AI chạy qua Ollama (`{MODEL_NAME}`) "
            "với streaming thời gian thực. Mình có thể giúp gì cho bạn?"
        )
    ).send()


@cl.on_message
async def main(message: cl.Message):
    """Nhận tin nhắn, stream phần suy luận vào cl.Step và câu trả lời ra khung chat."""
    interaction: list[dict[str, str]] | None = cl.user_session.get("interaction")
    if interaction is None:
        interaction = [{"role": "system", "content": "You are a helpful assistant."}]
        cl.user_session.set("interaction", interaction)
    interaction.append({"role": "user", "content": message.content})

    splitter = ThinkTagSplitter()
    thinking_step: cl.Step | None = None
    answer_msg: cl.Message | None = None
    answer_chunks: list[str] = []

    async def emit_pieces(thought_piece: str, answer_piece: str, stack: AsyncExitStack) -> None:
        nonlocal thinking_step, answer_msg

        if thought_piece:
            if thinking_step is None:
                thinking_step = await stack.enter_async_context(
                    cl.Step(name="Quá trình suy luận (Thinking)", type="llm")
                )
            await thinking_step.stream_token(thought_piece)

        if answer_piece:
            if answer_msg is None:
                answer_piece = answer_piece.lstrip("\r\n")
                if not answer_piece.strip():
                    return
                if thinking_step is not None:
                    await stack.aclose()
                    thinking_step = None
                answer_msg = cl.Message(content="")
                await answer_msg.send()
            answer_chunks.append(answer_piece)
            await answer_msg.stream_token(answer_piece)

    try:
        async with AsyncExitStack() as stack:
            stream = await client.chat(
                model=MODEL_NAME,
                messages=interaction,
                stream=True,
            )

            async for chunk in stream:
                msg_part = chunk.message
                thinking_text = getattr(msg_part, "thinking", None) or ""
                content_text = msg_part.content or ""

                if thinking_text:
                    await emit_pieces(thinking_text, "", stack)

                if content_text:
                    thought_piece, answer_piece = splitter.feed(content_text)
                    await emit_pieces(thought_piece, answer_piece, stack)

            rem_thought, rem_answer = splitter.flush()
            await emit_pieces(rem_thought, rem_answer, stack)
    except Exception as exc:
        if interaction and interaction[-1]["role"] == "user":
            interaction.pop()
        await cl.Message(
            content=(
                f"Không thể kết nối tới Ollama (`{os.getenv('OLLAMA_HOST', 'http://127.0.0.1:11434')}`): `{exc}`\n\n"
                "Hãy kiểm tra lại Cell 4 trên Google Colab vẫn đang chạy và biến `OLLAMA_HOST` trong Terminal Codespaces."
            )
        ).send()
        return

    if answer_msg is not None:
        await answer_msg.update()
        interaction.append({"role": "assistant", "content": "".join(answer_chunks)})
    elif interaction and interaction[-1]["role"] == "user":
        interaction.pop()
