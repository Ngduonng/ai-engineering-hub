# Tự xây dựng Local MCP Client với LlamaIndex

Dự án này minh họa cách xây dựng một **local MCP (Model Context Protocol) client** sử dụng LlamaIndex. Client sẽ kết nối tới một local MCP server (cung cấp các công cụ như cơ sở dữ liệu SQLite) và cho phép bạn tương tác với nó bằng ngôn ngữ tự nhiên cùng các agent có khả năng gọi công cụ — tất cả đều chạy cục bộ trên máy của bạn.


### Thiết lập

Để đồng bộ các gói phụ thuộc, chạy lệnh:

```sh
uv sync
```

---

## Cách sử dụng

- Khởi động local MCP server (ví dụ: SQLite demo server đi kèm):

```sh
uv run server.py --server_type=sse
```

- Chạy client (chọn script client phù hợp, ví dụ `client.py` cho OpenAI hoặc `ollama_client.py` cho Ollama):

```sh
uv run client.py
```

- Tương tác với agent trong terminal của bạn. Nhập tin nhắn và agent sẽ sử dụng các công cụ có sẵn để trả lời truy vấn của bạn.

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Data Science khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork repository và gửi pull request với những cải tiến của bạn.