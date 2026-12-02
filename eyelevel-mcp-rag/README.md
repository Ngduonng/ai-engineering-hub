# Xây dựng MCP server cho RAG trên các tài liệu thực tế phức tạp

Server này tận dụng khả năng tìm kiếm và truy xuất tài liệu tiên tiến nhất của [GroundX](https://eyelevel.ai/).

Bạn có thể thử nghiệm nhanh trên các tài liệu phức tạp của riêng mình [tại đây](https://eyelevel.ai/).

### Cài đặt

Để đồng bộ các thư viện phụ thuộc, chạy lệnh:

```sh
uv sync
```

### Biến môi trường

Bạn cần thiết lập các biến môi trường sau:

```sh
GROUNDX_API_KEY=...
```
[Lấy GroundX API key của bạn tại đây](https://eyelevel.ai/)

Đảm bảo các biến này được cấu hình chính xác trước khi chạy ứng dụng, sử dụng `.env.example` làm tham khảo và tạo file `.env` của riêng bạn.

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận miễn phí eBook Data Science** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi đăng ký bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, kiến thức chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork repository và gửi pull request với các cải tiến của bạn.
