# Agentic RAG tích hợp MCP sử dụng Bright Data và Qdrant

Dự án này triển khai một hệ thống viết sách tự động sử dụng các AI Agent.
- [Bright Data](https://brdta.com/dailydoseofds) được dùng để thu thập dữ liệu từ web
- Qdrant làm Vector Database cục bộ.
- Cursor IDE làm MCP client.


---
## Thiết lập và cài đặt

**Lấy BrightData API Key**:
- Truy cập [Bright Data](https://brdta.com/dailydoseofds) và đăng ký tài khoản.
- Chọn "Proxies & Scraping" và tạo một "SERP API" mới
- Chọn "Native proxy-based access"
- Bạn sẽ thấy username và password của mình tại đó.
- Lưu thông tin này vào tệp `.env`.

```
BRIGHDATA_USERNAME="..."
BRIGHDATA_PASSWORD="..."
```

**Cài đặt các gói phụ thuộc**:
   Đảm bảo bạn đã cài đặt Python 3.11 trở lên.
   ```bash
   pip install mcp qdrant-client
   ```

---

## Chạy dự án

Trước tiên, khởi chạy một Docker container Qdrant như sau (đảm bảo bạn đã tải xuống Docker):

   ```bash
   docker run -p 6333:6333 -p 6334:6334 \
   -v $(pwd)/qdrant_storage:/qdrant/storage:z \
   qdrant/qdrant
   ```

Tiếp theo, mở tệp `notebook.ipynb` và chạy đoạn mã để tạo một collection trong Vector Database của bạn.

Cuối cùng, thiết lập local MCP server của bạn như sau:
- Vào phần cài đặt của Cursor
- Chọn MCP 
- Thêm một global MCP server mới.

Trong tệp JSON, thêm nội dung sau:
```json
{
  "mcpServers": {
      "mcp-rag-app": {
          "command": "python",
          "args": ["/absolute/path/to/server.py"],
          "host": "127.0.0.1",
          "port": 8080,
          "timeout": 30000
      }
  }
}
```

Hoàn tất! Bây giờ bạn có thể tương tác với Vector Database của mình và chuyển sang tìm kiếm web dự phòng khi cần thiết.

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Data Science khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork repository và gửi pull request với những cải tiến của bạn.
