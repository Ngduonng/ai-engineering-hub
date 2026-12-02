from contextlib import AsyncExitStack
from dataclasses import dataclass, field
import os
import time

import chainlit as cl
from ollama import AsyncClient

MODEL_NAME = os.getenv("OLLAMA_MODEL", "deepseek-r1")
SYSTEM_PROMPT = "You are a helpful assistant."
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


@dataclass
class TurnMetrics:
    """Số liệu token và hiệu năng cho một lượt hỏi-đáp từ Ollama."""

    turn_index: int
    prompt_preview: str
    prompt_tokens: int
    output_tokens: int
    total_tokens: int
    thinking_chars: int
    answer_chars: int
    est_thinking_tokens: int
    est_answer_tokens: int
    load_sec: float
    prompt_eval_sec: float
    eval_sec: float
    total_sec: float
    tokens_per_sec: float


@dataclass
class SessionStats:
    """Lưu trữ thống kê token tích lũy trong một phiên chat."""

    turns: list[TurnMetrics] = field(default_factory=list)

    @property
    def total_prompt_tokens(self) -> int:
        return sum(t.prompt_tokens for t in self.turns)

    @property
    def total_output_tokens(self) -> int:
        return sum(t.output_tokens for t in self.turns)

    @property
    def grand_total_tokens(self) -> int:
        return sum(t.total_tokens for t in self.turns)


def build_turn_metrics(
    turn_index: int,
    user_prompt: str,
    final_chunk: object | None,
    thinking_chars: int,
    answer_chars: int,
    wall_sec: float,
) -> TurnMetrics:
    """Trích xuất và tính toán thống kê token từ chunk cuối (`done=True`) của Ollama."""

    def _num(field_name: str) -> int:
        if final_chunk is None:
            return 0
        val = (
            final_chunk.get(field_name)
            if isinstance(final_chunk, dict)
            else getattr(final_chunk, field_name, 0)
        )
        return int(val or 0)

    prompt_tokens = _num("prompt_eval_count")
    output_tokens = _num("eval_count")
    load_sec = _num("load_duration") / 1e9
    prompt_eval_sec = _num("prompt_eval_duration") / 1e9
    eval_sec = _num("eval_duration") / 1e9
    total_sec = (_num("total_duration") / 1e9) or wall_sec
    tokens_per_sec = (output_tokens / eval_sec) if (eval_sec > 0 and output_tokens > 0) else 0.0

    total_chars = thinking_chars + answer_chars
    if total_chars > 0 and output_tokens > 0:
        est_thinking_tokens = round(output_tokens * (thinking_chars / total_chars))
        est_answer_tokens = max(0, output_tokens - est_thinking_tokens)
    else:
        est_thinking_tokens = 0
        est_answer_tokens = 0

    clean_prompt = " ".join(user_prompt.split())
    preview = clean_prompt[:45] + ("..." if len(clean_prompt) > 45 else "")

    return TurnMetrics(
        turn_index=turn_index,
        prompt_preview=preview,
        prompt_tokens=prompt_tokens,
        output_tokens=output_tokens,
        total_tokens=prompt_tokens + output_tokens,
        thinking_chars=thinking_chars,
        answer_chars=answer_chars,
        est_thinking_tokens=est_thinking_tokens,
        est_answer_tokens=est_answer_tokens,
        load_sec=load_sec,
        prompt_eval_sec=prompt_eval_sec,
        eval_sec=eval_sec,
        total_sec=total_sec,
        tokens_per_sec=tokens_per_sec,
    )


def format_powertool_title(m: TurnMetrics) -> str:
    """Tạo dòng tóm tắt gọn cho thanh tiêu đề Powertool dưới mỗi câu trả lời."""
    return (
        f"Powertool | {m.total_tokens:,} tokens "
        f"(In: {m.prompt_tokens:,} | Out: {m.output_tokens:,}) "
        f"| {m.tokens_per_sec:.1f} tok/s | {m.total_sec:.1f}s"
    )


def format_powertool_detail(m: TurnMetrics, stats: SessionStats) -> str:
    """Tạo bảng chi tiết token & độ trễ của lượt hiện tại và tổng cả phiên."""
    prev_prompt = stats.turns[-2].prompt_tokens if len(stats.turns) >= 2 else None
    delta_str = f" ({m.prompt_tokens - prev_prompt:+,} so với lượt trước)" if prev_prompt is not None else ""

    total_chars = m.thinking_chars + m.answer_chars
    think_pct = (m.thinking_chars / total_chars * 100) if total_chars > 0 else 0.0
    ans_pct = (m.answer_chars / total_chars * 100) if total_chars > 0 else 0.0

    return "\n".join(
        [
            f"### Phân tích Token (Lượt #{m.turn_index} - `{MODEL_NAME}`)",
            "",
            "| Chỉ số | Giá trị | Ghi chú |",
            "| :--- | ---: | :--- |",
            f"| **Input tokens (`prompt_eval_count`)** | `{m.prompt_tokens:,}` | System + lịch sử + câu hỏi{delta_str} |",
            f"| **Output tokens (`eval_count`)** | `{m.output_tokens:,}` | Toàn bộ token sinh ra |",
            f"| **Tổng token lượt này** | **`{m.total_tokens:,}`** | Input + Output |",
            f"| ↳ Ước tính phần Suy luận (Thinking) | `~{m.est_thinking_tokens:,}` | {think_pct:.0f}% độ dài sinh (`{m.thinking_chars:,}` ký tự) |",
            f"| ↳ Ước tính phần Trả lời (Answer) | `~{m.est_answer_tokens:,}` | {ans_pct:.0f}% độ dài sinh (`{m.answer_chars:,}` ký tự) |",
            "",
            "### Hiệu năng xử lý (Ollama)",
            "",
            "| Thông số | Giá trị |",
            "| :--- | ---: |",
            f"| **Tốc độ sinh token** | `{m.tokens_per_sec:.1f} tokens/s` |",
            f"| **Thời gian nạp model (`load_duration`)** | `{m.load_sec:.2f}s` |",
            f"| **Thời gian đọc prompt (`prompt_eval`)** | `{m.prompt_eval_sec:.2f}s` |",
            f"| **Thời gian sinh câu trả lời (`eval`)** | `{m.eval_sec:.2f}s` |",
            f"| **Tổng thời gian (`total_duration`)** | `{m.total_sec:.2f}s` |",
            "",
            f"**Tích lũy cả phiên ({len(stats.turns)} lượt):** "
            f"`{stats.grand_total_tokens:,}` tokens "
            f"(In: `{stats.total_prompt_tokens:,}` | Out: `{stats.total_output_tokens:,}`). "
            "Gõ `/stats` để xem bảng toàn phiên.",
        ]
    )


def format_session_dashboard(stats: SessionStats) -> str:
    """Tạo báo cáo tổng hợp toàn phiên khi người dùng gõ `/stats`."""
    if not stats.turns:
        return "Chưa có lượt hỏi-đáp nào được ghi nhận trong phiên này. Hãy gửi một câu hỏi trước nhé!"

    avg_tps = sum(t.tokens_per_sec for t in stats.turns) / len(stats.turns)
    rows = [
        f"## Powertool: Thống kê Token toàn phiên (`{MODEL_NAME}`)",
        "",
        f"- **Số lượt đã hỏi:** `{len(stats.turns)}`",
        f"- **Tổng Input tokens:** `{stats.total_prompt_tokens:,}`",
        f"- **Tổng Output tokens:** `{stats.total_output_tokens:,}`",
        f"- **Tổng cộng cả phiên:** **`{stats.grand_total_tokens:,}` tokens**",
        f"- **Tốc độ sinh trung bình:** `{avg_tps:.1f} tokens/s`",
        "",
        "| Lượt | Câu hỏi | Input | Output | Tổng | Tốc độ | Thời gian |",
        "| :---: | :--- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for t in stats.turns:
        safe_preview = t.prompt_preview.replace("|", "\\|")
        rows.append(
            f"| #{t.turn_index} | {safe_preview} | {t.prompt_tokens:,} | {t.output_tokens:,} "
            f"| {t.total_tokens:,} | {t.tokens_per_sec:.1f} tok/s | {t.total_sec:.1f}s |"
        )
    return "\n".join(rows)


def _init_session() -> tuple[list[dict[str, str]], SessionStats]:
    """Khởi tạo lịch sử chat và bộ đếm thống kê mới cho phiên hiện tại."""
    interaction = [{"role": "system", "content": SYSTEM_PROMPT}]
    stats = SessionStats()
    cl.user_session.set("interaction", interaction)
    cl.user_session.set("stats", stats)
    return interaction, stats


@cl.on_chat_start
async def start_chat():
    """Khởi tạo bộ nhớ hội thoại và bộ đếm Powertool cho phiên chat mới."""
    _init_session()
    await cl.Message(
        content=(
            f"Xin chào! Mình là trợ lý AI chạy qua Ollama (`{MODEL_NAME}`) "
            "với streaming thời gian thực và **Powertool đánh giá Token**.\n\n"
            "Mẹo: Gõ `/stats` để xem bảng thống kê token cả phiên, `/reset` để làm mới hội thoại, hoặc `/help` để xem trợ giúp."
        )
    ).send()


async def _handle_command(cmd: str, stats: SessionStats) -> bool:
    """Xử lý các lệnh Powertool (`/stats`, `/reset`, `/help`). Trả về True nếu đã xử lý."""
    normalized = cmd.strip().lower()
    if normalized == "/stats":
        await cl.Message(content=format_session_dashboard(stats)).send()
        return True
    if normalized == "/reset":
        _init_session()
        await cl.Message(content="Đã xóa lịch sử hội thoại và đặt lại bộ đếm token Powertool về `0`.").send()
        return True
    if normalized == "/help":
        await cl.Message(
            content=(
                "### Lệnh Powertool hỗ trợ\n"
                "- `/stats`: Xem bảng thống kê Input/Output tokens và tốc độ xử lý của tất cả các lượt trong phiên.\n"
                "- `/reset`: Xóa lịch sử hội thoại để bắt đầu phiên đo token mới từ đầu.\n"
                "- `/help`: Hiện danh sách lệnh này."
            )
        ).send()
        return True
    return False


@cl.on_message
async def main(message: cl.Message):
    """Nhận tin nhắn, stream suy luận/trả lời và gắn báo cáo token Powertool."""
    interaction: list[dict[str, str]] | None = cl.user_session.get("interaction")
    stats: SessionStats | None = cl.user_session.get("stats")
    if interaction is None or stats is None:
        interaction, stats = _init_session()

    if await _handle_command(message.content, stats):
        return

    interaction.append({"role": "user", "content": message.content})

    splitter = ThinkTagSplitter()
    thinking_step: cl.Step | None = None
    answer_msg: cl.Message | None = None
    thinking_chars = 0
    answer_chunks: list[str] = []
    final_chunk = None
    started_at = time.perf_counter()

    async def emit_pieces(thought_piece: str, answer_piece: str, stack: AsyncExitStack) -> None:
        nonlocal thinking_step, answer_msg, thinking_chars

        if thought_piece:
            thinking_chars += len(thought_piece)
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

                if getattr(chunk, "done", False):
                    final_chunk = chunk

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

    wall_sec = time.perf_counter() - started_at
    full_answer = "".join(answer_chunks)

    if answer_msg is not None:
        await answer_msg.update()
        interaction.append({"role": "assistant", "content": full_answer})
    elif interaction and interaction[-1]["role"] == "user":
        interaction.pop()

    if final_chunk is not None or thinking_chars > 0 or full_answer:
        metrics = build_turn_metrics(
            turn_index=len(stats.turns) + 1,
            user_prompt=message.content,
            final_chunk=final_chunk,
            thinking_chars=thinking_chars,
            answer_chars=len(full_answer),
            wall_sec=wall_sec,
        )
        stats.turns.append(metrics)
        async with cl.Step(name=format_powertool_title(metrics), type="tool") as powertool_step:
            powertool_step.output = format_powertool_detail(metrics, stats)
