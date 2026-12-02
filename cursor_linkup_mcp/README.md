# Xây dựng MCP server của riêng bạn cho Cursor

Chúng ta đang xây dựng một MCP server tùy chỉnh, kết nối với Cursor và cho phép thực hiện tìm kiếm web chuyên sâu bằng [Linkup](https://www.linkup.so/) và RAG bằng LlamaIndex.


### Xem hướng dẫn này trên YouTube
[![Watch this tutorial on YouTube](https://github.com/patchy631/ai-engineering-hub/blob/main/cursor_linkup_mcp/assets/thumbnail.png)](https://youtu.be/XMVzT8X0QTA)

### Cài đặt

Để đồng bộ các thư viện phụ thuộc, chạy lệnh:

```sh
uv sync
```

### Biến môi trường

Bạn cần thiết lập các biến môi trường sau:

```sh
LINKUP_API_KEY=...
OPENAI_API_KEY=...
```
[Lấy Linkup API key của bạn tại đây](https://www.linkup.so/)

Đảm bảo các biến này được cấu hình chính xác trước khi chạy ứng dụng.

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận miễn phí eBook Data Science** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi đăng ký bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, kiến thức chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork repository và gửi pull request với các cải tiến của bạn.
