# Demo Graphiti MCP

Chúng tôi triển khai một MCP server và tích hợp AI Agent để tận dụng Graphiti của Zep cho bộ nhớ bền vững và tính liên tục của ngữ cảnh giữa Cursor và Claude. Điều này cho phép các AI Agent chạy trên Cursor và Claude kết nối với MCP để khám phá công cụ động, chọn công cụ tối ưu cho một truy vấn cụ thể và đưa ra phản hồi dựa trên các tương tác trước đó, trong khi Graphiti đảm bảo ngữ cảnh nhất quán trên cả hai nền tảng client.

Chúng tôi sử dụng:

- Graphiti của [Zep AI](https://www.getzep.com/) làm lớp bộ nhớ (memory layer) cho AI Agent
- Cursor và Claude (đóng vai trò MCP Host)

## Thiết lập

Làm theo các bước sau để thiết lập dự án trước khi chạy MCP server.

### Clone kho lưu trữ GitHub

```bash
git clone https://github.com/getzep/graphiti.git
cd graphiti/mcp_server
```

### Cài đặt các thư viện phụ thuộc

```bash
uv sync
```

### Cấu hình

Trước khi chạy MCP server, bạn cần cấu hình các biến môi trường. Dưới đây là nội dung tệp `.env` bạn cần tạo trong thư mục `graphiti/mcp_server`:

```dotenv
# Neo4j Database Configuration
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=demodemo

# OpenAI API Configuration
OPENAI_API_KEY=<your_openai_api_key>
MODEL_NAME=gpt-4.1-mini
```

## Sử dụng MCP Server

Graphiti MCP server có thể được chạy bằng Docker hoặc trực tiếp bằng Python. Docker được khuyên dùng để vận hành, trong khi chạy trực tiếp bằng Python hữu ích cho việc khắc phục sự cố.

### Chạy MCP Server

Việc triển khai bằng Docker sẽ khởi động cả cơ sở dữ liệu Neo4j và Graphiti MCP server.

Khởi động các dịch vụ bằng Docker Compose:

```bash
docker compose up
```

**Lưu ý**: Khi chạy Docker Compose cho cả cơ sở dữ liệu Neo4j và Graphiti MCP server, nếu bạn gặp lỗi `No server info found` trong nhật ký (logs) của MCP, hãy thử chạy server trực tiếp bằng Python để kiểm tra sự cố.

```bash
uv run graphiti_mcp_server.py --model gpt-4.1-mini --transport sse
```

### Tích hợp các MCP Client

- **Cursor**: Dưới đây là cấu hình của tệp `mcp.json` để tích hợp MCP server với Cursor:

```json
{
  "mcpServers": {
    "Graphiti": {
      "url": "http://localhost:8000/sse"
    }
  }
}
```

- **Claude**: Dưới đây là cấu hình của tệp `claude_desktop_config.json` để tích hợp MCP server với Claude:

```json
{
  "mcpServers": {
    "graphiti": {
      "transport": "stdio",
      "command": "/Users/avichawla/.local/bin/uv",
      "args": [
        "run",
        "--isolated",
        "--directory",
        "/Users/avichawla/Desktop/posts/graphiti/mcp_server",
        "--project",
        ".",
        "graphiti_mcp_server.py",
        "--transport",
        "stdio"
      ]
    }
  }
}
```

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ Sách điện tử Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật những hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Hãy thoải mái fork kho lưu trữ này và gửi pull request kèm theo các cải tiến của bạn.
