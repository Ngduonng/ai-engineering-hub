# video-RAG tích hợp MCP sử dụng Ragie

Dự án này minh họa cách xây dựng một hệ thống Retrieval Augmented Generation (RAG) dựa trên video được hỗ trợ bởi Model Context Protocol (MCP). Hệ thống sử dụng khả năng nạp (ingestion) và truy xuất video của [Ragie](https://www.ragie.ai/) để cho phép tìm kiếm ngữ nghĩa và hỏi đáp trên nội dung video, đồng thời tích hợp chúng dưới dạng các công cụ MCP thông qua Cursor IDE.

Chúng tôi sử dụng stack công nghệ sau:
- Ragie để nạp + truy xuất video (video-RAG)
- Cursor làm MCP host

---
## Thiết lập và Cài đặt

Đảm bảo bạn đã cài đặt Python 3.12 trở lên trên hệ thống của mình.

### Cài đặt uv
Trước tiên, hãy cài đặt uv và thiết lập dự án cùng môi trường Python:
```bash
# MacOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Cài đặt các gói phụ thuộc
```bash
# Create a new directory for our project
uv init project-name
cd project-name

# Create virtual environment and activate it
uv venv
source .venv/bin/activate  # MacOS/Linux

.venv\Scripts\activate     # Windows

# Install dependencies
uv sync
```

### Cấu hình biến môi trường

Sao chép `.env.example` sang `.env` và cấu hình các biến môi trường sau:
```
RAGIE_API_KEY=your_ragie_api_key
```

## Chạy dự án

Trước tiên, thiết lập MCP server của bạn như sau:
- Vào phần cài đặt của Cursor
- Chọn MCP Tools
- Thêm một global MCP server mới.

Trong tệp JSON, thêm nội dung sau:
```json
{
    "mcpServers": {
        "ragie": {
            "command": "uv",
            "args": [
                "--directory",
                "/absolute/path/to/project_root",
                "run",
                "server.py"
            ],
            "env": {
                "RAGIE_API_KEY": "YOUR_RAGIE_API_KEY"
            }
        }
    }
}
```

Bây giờ bạn sẽ thấy MCP server được liệt kê trong phần cài đặt MCP. Trong cài đặt MCP của Cursor, hãy đảm bảo bật nút chuyển đổi để kết nối server với host.

Hoàn tất! Server của bạn hiện đã sẵn sàng và đang chạy. 

MCP server tùy chỉnh có 3 công cụ:
- `ingest_data_tool`: Nạp dữ liệu video vào Ragie index
- `retrieve_data_tool`: Truy xuất dữ liệu liên quan từ video dựa trên truy vấn của người dùng
- `show_video_tool`: Tạo một đoạn video ngắn từ phân đoạn được chỉ định trong video gốc 

Bây giờ bạn có thể nạp video, truy xuất dữ liệu liên quan và truy vấn tất cả bằng Cursor Agent.
Agent thậm chí có thể tạo các đoạn video mong muốn từ video của bạn chỉ với một truy vấn duy nhất.

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Data Science khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork repository và gửi pull request với những cải tiến của bạn. 