# Workflow đa agent tạo bản tóm tắt với ACP

Một bản minh họa đơn giản về Agent Communication Protocol (ACP), cho thấy cách hai agent được xây dựng bằng các framework khác nhau (CrewAI và Smolagents) có thể phối hợp liền mạch để tạo và xác minh bản tóm tắt nghiên cứu.

---

## Cài đặt và Thiết lập

1. **Cài đặt Ollama:**
   ```bash
   # Setting up Ollama on linux
   curl -fsSL https://ollama.com/install.sh | sh

   # Pull the Qwen2.5 model
   ollama pull qwen2.5:14b
   ```

2. **Cài đặt các thư viện phụ thuộc của dự án:**

    Đảm bảo hệ thống của bạn đã cài đặt Python 3.10 trở lên.

    Trước tiên, cài đặt `uv` và thiết lập môi trường:
    ```bash
    # MacOS/Linux
    curl -LsSf https://astral.sh/uv/install.sh | sh

    # Windows
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```

    Cài đặt các thư viện phụ thuộc:
    ```bash
    # Create a new directory for our project
    uv init acp-project
    cd acp-project

    # Create virtual environment and activate it
    uv venv
    source .venv/bin/activate  # MacOS/Linux

    .venv\Scripts\activate     # Windows

    # Install dependencies
    uv add acp-sdk crewai smolagents duckduckgo-search ollama
    ```

Bạn cũng có thể sử dụng bất kỳ nhà cung cấp LLM nào khác như OpenAI hoặc Anthropic. Tạo một tệp `.env` và thêm các API key của bạn
```
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
```

## Cách sử dụng
Khởi động hai máy chủ ACP trong các terminal riêng biệt:

```bash
# Terminal 1
uv run crew_acp_server.py

# Terminal 2
uv run smolagents_acp_server.py
```

Chạy ACP client để kích hoạt workflow của agent:

```bash
uv run acp_client.py
```

Kết quả đầu ra:

Một bản tóm tắt tổng quát từ agent thứ nhất

Một phiên bản đã được kiểm chứng thông tin và cập nhật từ agent thứ hai

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận ngay một cuốn eBook Khoa học Dữ liệu MIỄN PHÍ** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các hướng dẫn, phân tích chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn.
