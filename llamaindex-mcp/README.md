# Tự xây dựng Local MCP Client với LlamaIndex

Dự án này minh họa cách xây dựng một **MCP (Model Context Protocol) Client** bằng LlamaIndex. Client sẽ kết nối tới một local MCP Server (`server.py` sử dụng FastMCP + SQLite) để AI Agent có thể tự khám phá tool (`add_data`, `read_data`), sinh câu lệnh SQL và thao tác cơ sở dữ liệu bằng ngôn ngữ tự nhiên.

---

## Thiết lập

Đồng bộ các gói phụ thuộc (khóa sẵn Python 3.12 qua `.python-version` để khớp wheel của `uv.lock`):

```bash
cd llamaindex-mcp
deactivate 2>/dev/null || true   # Tắt .venv cũ nếu đang bật từ bài khác
uv sync --python 3.12
```

---

## Cách sử dụng (trên GitHub Codespaces + Google Colab)

### 1. Bật Ollama trên Google Colab
Chạy [`colab_ollama_bridge.ipynb`](../colab_ollama_bridge.ipynb) với model hỗ trợ Tool Calling tốt như **`qwen3:8b`** (hoặc `qwen2.5:7b` / `llama3.2`) và lấy link Pinggy `https://xxxx.run.pinggy-free.link`.

### 2. Terminal 1 (Codespaces) — Khởi động MCP Server (SSE)
```bash
cd llamaindex-mcp
uv run server.py --server_type=sse
```
Server sẽ lắng nghe tại `http://127.0.0.1:8000/sse` và tạo file cơ sở dữ liệu `demo.db` (bảng `people`).

### 3. Terminal 2 (Codespaces) — Chạy MCP Client
```bash
cd llamaindex-mcp
export OLLAMA_HOST="https://<link-pinggy-cua-ban>"
export OLLAMA_MODEL="qwen3:8b"   # Khớp với model đã pull trên Colab
uv run ollama_client.py
```

*(Hoặc bạn có thể mở trực tiếp notebook [`ollama_client.ipynb`](./ollama_client.ipynb) và chạy từng cell trên kernel `.venv`.)*

### 4. Thử tương tác với Agent trong Terminal
Thử gõ lần lượt:
* `Add to the db: Rafael Nadal, age 39, tennis player`
* `Thêm vào db: Nguyễn Văn A, 25 tuổi, AI Engineer`
* `Hiển thị tất cả mọi người trong database`

Terminal sẽ in rõ quá trình Agent tự gọi MCP Tool (`[MCP ToolCall] add_data(...)`, `[MCP ToolResult] ...`) trước khi trả câu trả lời cuối cùng.

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Data Science khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork repository và gửi pull request với những cải tiến của bạn.
