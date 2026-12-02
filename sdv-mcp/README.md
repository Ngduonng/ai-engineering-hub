# SDV MCP Server

Chúng ta sẽ triển khai một MCP server để điều phối Synthetic Data Vault (SDV) nhằm tạo dữ liệu tổng hợp (synthetic data) hoàn toàn cục bộ. Các agent sẽ có thể kết nối để khám phá công cụ, sau đó tạo, đánh giá thống kê và trực quan hóa các tập dữ liệu tổng hợp dựa trên dữ liệu dạng bảng thực tế của chúng ta.

Chúng tôi sử dụng:

- [SDV](https://docs.sdv.dev/sdv) để tạo dữ liệu tổng hợp cho dữ liệu dạng bảng
- Cursor (MCP Host)

## Thiết lập

Chạy các lệnh sau tại thư mục gốc của dự án

### Cài đặt các thư viện phụ thuộc

```bash
uv sync
```

### Sử dụng MCP Server

Chạy MCP server với tệp cấu hình đã tạo tên là `mcp.json` ở phạm vi toàn cục (global) hoặc trong thư mục dự án hiện tại. Dưới đây là mã cấu hình MCP toàn cục để chạy server:

```json
{
  "mcpServers": {
    "sdv_mcp": {
      "command": "uv",
      "args": [
        "--directory",
        "/Users/akshay/Eigen/ai-engineering-hub/sdv-mcp",
        "run",
        "--with",
        "mcp",
        "server.py"
      ]
    }
  }
}
```

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Hãy thoải mái fork repository này và gửi pull request với các cải tiến của bạn.
