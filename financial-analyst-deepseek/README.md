# Chuyên viên Phân tích Tài chính tích hợp MCP sử dụng CrewAI và Deepseek-R1

Dự án này triển khai một workflow agentic phân tích tài chính, giúp phân tích dữ liệu thị trường chứng khoán và cung cấp các nhận định chuyên sâu.

Chúng ta sử dụng:
- CrewAI để điều phối đa tác nhân (multi-agent orchestration).
- Ollama để phục vụ Deepseek-R1 cục bộ.
- Cursor IDE làm MCP host.

---
## Thiết lập và cài đặt

**Cài đặt Ollama**

```bash
# Setting up Ollama on linux
curl -fsSL https://ollama.com/install.sh | sh

# Pull the Deepseek-R1 model
ollama pull deepseek-r1
```

**Cài đặt thư viện phụ thuộc**

   Đảm bảo bạn đã cài đặt Python 3.12 trở lên.

   Bạn có thể dùng `uv` để cài đặt trực tiếp các thư viện phụ thuộc cần thiết (khuyến nghị).
   ```bash
    uv sync
   ```

   Hoặc bạn cũng có thể dùng `pip` để cài đặt các thư viện phụ thuộc sau vào môi trường cục bộ của mình.
   ```bash
   pip install crewai crewai-tools ollama mcp pydantic yfinance pandas matplotlib
   ```

---

## Chạy dự án

Trước tiên, thiết lập MCP server của bạn như sau:
- Vào phần cài đặt (settings) của Cursor
- Chọn MCP 
- Thêm một global MCP server mới.

Trong file JSON, thêm nội dung sau:
```json
{
    "mcpServers": {
        "financial-analyst": {
         "command": "uv",
            "args": [
                "--directory",
                "absolute/path/to/project_root",
                "run",
                "server.py"
            ]
        }
    }
}
```

Lúc này bạn sẽ thấy MCP server hiển thị trong phần cài đặt MCP.

Trong phần cài đặt MCP của Cursor, hãy đảm bảo bật nút gạt (toggle) để kết nối server với host. Xong! Server của bạn hiện đã hoạt động. 

Giờ đây bạn có thể trò chuyện với Cursor và phân tích dữ liệu thị trường chứng khoán. Chỉ cần cung cấp mã cổ phiếu và khung thời gian bạn muốn phân tích, rồi xem điều kỳ diệu diễn ra.

**Các câu truy vấn ví dụ**:
- "Hiển thị hiệu suất cổ phiếu của Tesla trong 3 tháng qua"
- "So sánh cổ phiếu Apple và Microsoft trong năm vừa qua"
- "Phân tích khối lượng giao dịch cổ phiếu Amazon trong tháng trước"

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận miễn phí eBook Data Science** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi đăng ký bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, kiến thức chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork repository và gửi pull request với các cải tiến của bạn.
