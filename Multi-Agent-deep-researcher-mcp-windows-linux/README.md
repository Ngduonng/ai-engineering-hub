# Agentic Deep Researcher

Chúng tôi đang xây dựng một trình nghiên cứu chuyên sâu đa tác tử (multi-agent deep researcher) được hỗ trợ bởi MCP, có khả năng thực hiện tìm kiếm web chuyên sâu bằng [Linkup](https://www.linkup.so/) và các agent được điều phối bằng CrewAI.

Chúng tôi sử dụng:

- [LinkUp](https://www.linkup.so/) (Công cụ tìm kiếm)
- CrewAI (Thiết kế Agentic)
- Deepseek R1 (LLM)
- Streamlit để đóng gói logic vào một giao diện tương tác

### Thiết lập

Chạy các lệnh sau tại thư mục gốc của dự án

```
uv sync
```


### Chạy ứng dụng

Chạy ứng dụng bằng lệnh:

```bash
streamlit run app.py
```

### Sử dụng như một máy chủ MCP

```json
{
  "mcpServers": {
    "crew_research": {
      "command": "uv",
      "args": [
        "--directory",
        "./Multi-Agent-deep-researcher-mcp-windows-linux",
        "run",
        "server.py"
      ],
      "env": {
        "LINKUP_API_KEY": "your_linkup_api_key_here"
      }
    }
  }
}
```
[Lấy Linkup API Key của bạn tại đây](https://www.linkup.so/)

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận miễn phí một cuốn eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ này và gửi pull request với các cải tiến của bạn.
