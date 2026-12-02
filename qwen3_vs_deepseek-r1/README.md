# So sánh Qwen3 của Alibaba và DeepSeek-R1 bằng RAG

Bài hướng dẫn này xây dựng một ứng dụng RAG sử dụng [LlamaIndex](https://www.llamaindex.ai/) để so sánh Qwen3 và DeepSeek-R1. Chúng tôi sử dụng [Opik](https://github.com/comet-ml/opik) để đánh giá và quan sát hệ thống, đây là công cụ mã nguồn mở 100% và tích hợp mượt mà với hầu hết các framework phổ biến.

### Thiết lập

Để đồng bộ các thư viện phụ thuộc, chạy lệnh:

```sh
uv sync
```


Tải xuống các mô hình Qwen3 và DeepSeek-R1 từ [Ollama](https://ollama.com/library) như sau:

```sh
ollama pull qwen3
ollama pull deepseek-r1
```

### Biến môi trường

Bạn cần thiết lập các biến môi trường sau:

```sh
OPIK_API_KEY=...
OPIK_USERNAME=...
```

Hãy đảm bảo các biến này được cấu hình chính xác trước khi chạy ứng dụng, sử dụng `.env.example` làm mẫu tham khảo và tạo tệp `.env` của riêng bạn.

Chạy ứng dụng Streamlit bằng lệnh `streamlit run app.py`

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork repository và gửi pull request với các cải tiến của bạn.
