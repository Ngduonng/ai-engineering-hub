from dataclasses import dataclass, field
import os
import time

import chainlit as cl
from ollama import AsyncClient

MODEL_NAME = os.getenv("OLLAMA_MODEL", "qwen2.5vl:7b")
SYSTEM_PROMPT = "You are a helpful multimodal assistant."
client = AsyncClient()  # Tự động đọc biến môi trường OLLAMA_HOST


@dataclass
class TurnMetrics:
    """Số liệu token, ảnh đính kèm và hiệu năng xử lý cho một lượt hỏi-đáp."""

    turn_index: int
    prompt_preview: str
    image_count: int
    prompt_tokens: int
    output_tokens: int
    total_tokens: int
    load_sec: float
    prompt_eval_sec: float
    eval_sec: float
    total_sec: float
    tokens_per_sec: float


@dataclass
class SessionStats:
    """Lưu trữ thống kê token và số ảnh tích lũy trong một phiên chat."""

    turns: list[TurnMetrics] = field(default_factory=list)

    @property
    def total_images(self) -> int:
        return sum(t.image_count for t in self.turns)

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
    image_count: int,
    final_chunk: object | None,
    wall_sec: float,
) -> TurnMetrics:
    """Trích xuất thống kê token từ chunk cuối (`done=True`) của Ollama."""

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

    clean_prompt = " ".join(user_prompt.split())
    preview = clean_prompt[:42] + ("..." if len(clean_prompt) > 42 else "")
    if image_count > 0:
        preview = f"[{image_count} ảnh] {preview}"

    return TurnMetrics(
        turn_index=turn_index,
        prompt_preview=preview,
        image_count=image_count,
        prompt_tokens=prompt_tokens,
        output_tokens=output_tokens,
        total_tokens=prompt_tokens + output_tokens,
        load_sec=load_sec,
        prompt_eval_sec=prompt_eval_sec,
        eval_sec=eval_sec,
        total_sec=total_sec,
        tokens_per_sec=tokens_per_sec,
    )


def format_powertool_title(m: TurnMetrics) -> str:
    """Tạo dòng tóm tắt gọn cho thanh tiêu đề Powertool dưới mỗi câu trả lời."""
    img_part = f" | {m.image_count} ảnh" if m.image_count > 0 else ""
    return (
        f"Powertool{img_part} | {m.total_tokens:,} tokens "
        f"(In: {m.prompt_tokens:,} | Out: {m.output_tokens:,}) "
        f"| {m.tokens_per_sec:.1f} tok/s | {m.total_sec:.1f}s"
    )


def format_powertool_detail(m: TurnMetrics, stats: SessionStats) -> str:
    """Tạo bảng chi tiết token, ảnh và độ trễ của lượt hiện tại."""
    prev_prompt = stats.turns[-2].prompt_tokens if len(stats.turns) >= 2 else None
    delta_str = f" ({m.prompt_tokens - prev_prompt:+,} so với lượt trước)" if prev_prompt is not None else ""
    img_note = f" + {m.image_count} ảnh" if m.image_count > 0 else ""

    return "\n".join(
        [
            f"### Phân tích Token Vision (Lượt #{m.turn_index} - `{MODEL_NAME}`)",
            "",
            "| Chỉ số | Giá trị | Ghi chú |",
            "| :--- | ---: | :--- |",
            f"| **Số ảnh gửi vào** | `{m.image_count}` | Ảnh được mã hóa thành vision tokens vào Input |",
            f"| **Input tokens (`prompt_eval_count`)** | `{m.prompt_tokens:,}` | System + lịch sử + prompt{img_note}{delta_str} |",
            f"| **Output tokens (`eval_count`)** | `{m.output_tokens:,}` | Câu trả lời sinh ra |",
            f"| **Tổng token lượt này** | **`{m.total_tokens:,}`** | Input + Output |",
            "",
            "### Hiệu năng xử lý (Ollama)",
            "",
            "| Thông số | Giá trị |",
            "| :--- | ---: |",
            f"| **Tốc độ sinh token** | `{m.tokens_per_sec:.1f} tokens/s` |",
            f"| **Thời gian nạp model (`load_duration`)** | `{m.load_sec:.2f}s` |",
            f"| **Thời gian đọc prompt & ảnh (`prompt_eval`)** | `{m.prompt_eval_sec:.2f}s` |",
            f"| **Thời gian sinh câu trả lời (`eval`)** | `{m.eval_sec:.2f}s` |",
            f"| **Tổng thời gian (`total_duration`)** | `{m.total_sec:.2f}s` |",
            "",
            f"**Tích lũy cả phiên ({len(stats.turns)} lượt, {stats.total_images} ảnh):** "
            f"`{stats.grand_total_tokens:,}` tokens "
            f"(In: `{stats.total_prompt_tokens:,}` | Out: `{stats.total_output_tokens:,}`). "
            "Gõ `/stats` để xem bảng toàn phiên.",
        ]
    )


def format_session_dashboard(stats: SessionStats) -> str:
    """Tạo báo cáo tổng hợp toàn phiên khi người dùng gõ `/stats`."""
    if not stats.turns:
        return "Chưa có lượt hỏi-đáp nào trong phiên này. Hãy gửi câu hỏi hoặc đính kèm ảnh để thử nhé!"

    avg_tps = sum(t.tokens_per_sec for t in stats.turns) / len(stats.turns)
    rows = [
        f"## Powertool: Thống kê Vision & Token toàn phiên (`{MODEL_NAME}`)",
        "",
        f"- **Số lượt đã hỏi:** `{len(stats.turns)}` (tổng `{stats.total_images}` ảnh)",
        f"- **Tổng Input tokens:** `{stats.total_prompt_tokens:,}`",
        f"- **Tổng Output tokens:** `{stats.total_output_tokens:,}`",
        f"- **Tổng cộng cả phiên:** **`{stats.grand_total_tokens:,}` tokens**",
        f"- **Tốc độ sinh trung bình:** `{avg_tps:.1f} tokens/s`",
        "",
        "| Lượt | Nội dung | Input | Output | Tổng | Tốc độ | Thời gian |",
        "| :---: | :--- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for t in stats.turns:
        safe_preview = t.prompt_preview.replace("|", "\\|")
        rows.append(
            f"| #{t.turn_index} | {safe_preview} | {t.prompt_tokens:,} | {t.output_tokens:,} "
            f"| {t.total_tokens:,} | {t.tokens_per_sec:.1f} tok/s | {t.total_sec:.1f}s |"
        )
    return "\n".join(rows)


def _init_session() -> tuple[list[dict[str, object]], SessionStats]:
    """Khởi tạo bộ nhớ hội thoại và bộ đếm thống kê mới cho phiên hiện tại."""
    interaction: list[dict[str, object]] = [{"role": "system", "content": SYSTEM_PROMPT}]
    stats = SessionStats()
    cl.user_session.set("interaction", interaction)
    cl.user_session.set("stats", stats)
    return interaction, stats


@cl.on_chat_start
async def start_chat():
    """Khởi tạo phiên chat đa phương thức (Text + Hình ảnh)."""
    _init_session()
    await cl.Message(
        content=(
            f"Xin chào! Mình là trợ lý AI Vision chạy qua Ollama (`{MODEL_NAME}`). "
            "Bạn có thể gửi câu hỏi chữ hoặc **đính kèm hình ảnh** trực tiếp vào khung chat!\n\n"
            "Mẹo: Gõ `/stats` để xem thống kê token (thấy rõ 1 tấm ảnh tốn thêm bao nhiêu Input tokens), "
            "`/reset` để làm mới hội thoại, hoặc `/help` để xem lệnh."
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
        await cl.Message(content="Đã xóa lịch sử hội thoại (gồm cả ảnh cũ) và đặt lại Powertool về `0`.").send()
        return True
    if normalized == "/help":
        await cl.Message(
            content=(
                "### Lệnh Powertool hỗ trợ\n"
                "- `/stats`: Xem bảng thống kê Input/Output tokens, số ảnh và tốc độ từng lượt.\n"
                "- `/reset`: Xóa lịch sử hội thoại để bắt đầu phiên mới từ đầu.\n"
                "- `/help`: Hiện danh sách lệnh này."
            )
        ).send()
        return True
    return False


@cl.on_message
async def main(message: cl.Message):
    """Nhận văn bản/ảnh, stream câu trả lời từ Ollama và gắn Powertool đo token."""
    interaction: list[dict[str, object]] | None = cl.user_session.get("interaction")
    stats: SessionStats | None = cl.user_session.get("stats")
    if interaction is None or stats is None:
        interaction, stats = _init_session()

    elements = message.elements or []
    image_paths = [el.path for el in elements if el.path and "image" in (el.mime or "")]

    if not image_paths and await _handle_command(message.content, stats):
        return

    prompt_text = message.content.strip() or (
        "Hãy mô tả chi tiết và phân tích nội dung trong hình ảnh này." if image_paths else ""
    )
    if not prompt_text:
        return

    user_entry: dict[str, object] = {"role": "user", "content": prompt_text}
    if image_paths:
        user_entry["images"] = image_paths
    interaction.append(user_entry)

    answer_msg: cl.Message | None = None
    answer_chunks: list[str] = []
    final_chunk = None
    started_at = time.perf_counter()

    try:
        stream = await client.chat(
            model=MODEL_NAME,
            messages=interaction,
            stream=True,
        )

        async for chunk in stream:
            content_piece = chunk.message.content or ""
            if content_piece:
                if answer_msg is None:
                    answer_msg = cl.Message(content="")
                    await answer_msg.send()
                answer_chunks.append(content_piece)
                await answer_msg.stream_token(content_piece)

            if getattr(chunk, "done", False):
                final_chunk = chunk
    except Exception as exc:
        if interaction and interaction[-1].get("role") == "user":
            interaction.pop()
        await cl.Message(
            content=(
                f"Không thể xử lý yêu cầu với Ollama (`{MODEL_NAME}` tại `{os.getenv('OLLAMA_HOST', 'http://127.0.0.1:11434')}`): `{exc}`\n\n"
                "Hãy kiểm tra lại model đã được pull trên Colab (`!ollama list`) và Cell 4 vẫn đang chạy."
            )
        ).send()
        return

    wall_sec = time.perf_counter() - started_at
    full_answer = "".join(answer_chunks)

    if answer_msg is not None:
        await answer_msg.update()
        interaction.append({"role": "assistant", "content": full_answer})
    elif interaction and interaction[-1].get("role") == "user":
        interaction.pop()

    if final_chunk is not None or full_answer:
        metrics = build_turn_metrics(
            turn_index=len(stats.turns) + 1,
            user_prompt=prompt_text,
            image_count=len(image_paths),
            final_chunk=final_chunk,
            wall_sec=wall_sec,
        )
        stats.turns.append(metrics)
        async with cl.Step(name=format_powertool_title(metrics), type="tool") as powertool_step:
            powertool_step.output = format_powertool_detail(metrics, stats)
