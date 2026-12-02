# Trợ lý AI Tối thượng (Ultimate AI Assistant) sử dụng MCP

Một ứng dụng Streamlit cung cấp giao diện trò chuyện để tương tác với các MCP (Model Context Protocol) server. Ứng dụng này cho phép bạn cấu hình nhiều MCP server và trò chuyện với chúng bằng ngôn ngữ tự nhiên.

Ngăn xếp công nghệ (Tech stack):
- [mcp-use](https://github.com/mcp-use/mcp-use) để kết nối LLM với các MCP server
- [Stagehand MCP](https://github.com/browserbase/mcp-server-browserbase) để truy cập trình duyệt
- [Firecrawl MCP](https://github.com/mendableai/firecrawl-mcp-server) để thu thập dữ liệu web (scraping)
- [Ragie MCP](https://github.com/ragieai/ragie-mcp-server) cho RAG đa phương thức (multimodal RAG)
- [Graphiti MCP](https://github.com/getzep/graphiti/tree/main/mcp_server) làm bộ nhớ (memory)
- [Terminal](https://github.com/wonderwhy-er/DesktopCommanderMCP) & [GitIngest](https://github.com/adhikasp/mcp-git-ingest) MCP

## Cài đặt

1. **Cài đặt các thư viện phụ thuộc**: 
   ```bash
   uv sync 
   ```

2. **Biến môi trường**:
   Tạo tệp `.env` với các API key của bạn:
   ```env
   OPENAI_API_KEY=your-openai-api-key
   FIRECRAWL_API_KEY=your-firecrawl-api-key
   RAGIE_API_KEY=your-ragie-api-key
   ```

3. **Thiết lập MCP Server**

    Mở `server.py` và cập nhật đường dẫn tới các MCP server theo hệ thống của bạn.

3. **Chạy ứng dụng**:
   ```bash
   streamlit run mcp_streamlit_app.py
   ```

## Hướng dẫn sử dụng

1. **Cấu hình MCP Server**:
   - Sử dụng thanh bên để nhập cấu hình MCP server của bạn ở định dạng JSON
   - Nhấp "Load Example Config" để xem cấu hình mẫu
   - Nhấp "Activate Configuration" để khởi tạo MCP client

2. **Trò chuyện với các công cụ MCP**:
   - Sau khi cấu hình xong, sử dụng giao diện trò chuyện để tương tác với các MCP server của bạn
   - Đặt câu hỏi về các công cụ hiện có hoặc yêu cầu thực hiện các hành động cụ thể
   - AI Agent sẽ sử dụng các công cụ MCP phù hợp để phản hồi

## Cấu hình mẫu

```json
{
  "mcpServers": {
    "stagehand": {
      "command": "node",
      "args": ["/path/to/stagehand/dist/index.js"],
      "env": {
        "OPENAI_API_KEY": "your-api-key",
        "LOCAL_CDP_URL": "http://localhost:9222"
      }
    },
    "firecrawl": {
      "command": "npx",
      "args": ["-y", "firecrawl-mcp"],
      "env": {
        "FIRECRAWL_API_KEY": "your-firecrawl-key"
      }
    }
  }
}
```

## 📬 Cập nhật thông tin mới nhất qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, góc nhìn chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork kho lưu trữ này và gửi pull request kèm theo các cải tiến của bạn.