# So sánh MetaAI Llama 4 và DeepSeek-R1 bằng RAG

Bài hướng dẫn này xây dựng một ứng dụng RAG sử dụng [LlamaIndex](https://www.llamaindex.ai/) để so sánh Llama 4 và DeepSeek-R1. Chúng tôi sử dụng [Opik](https://github.com/comet-ml/opik) cho việc đánh giá và giám sát (observability), một công cụ mã nguồn mở 100% và tích hợp mượt mà với hầu hết các framework phổ biến.

Bạn có thể nhanh chóng thử nghiệm trên các tài liệu phức tạp của riêng mình [tại đây](https://eyelevel.ai/).

### Thiết lập

Để đồng bộ các gói phụ thuộc, chạy lệnh:

```sh
uv sync
```

### Biến môi trường

Bạn cần thiết lập các biến môi trường sau:

```sh
GROQ_API_KEY=...
OPENAI_API_KEY=...
```
Cần có OpenAI API key để sử dụng o1 làm mô hình đánh giá (judge) trong quá trình evaluation.

Đảm bảo các biến này được cấu hình chính xác trước khi chạy ứng dụng; hãy tham khảo `.env.example` và tạo tệp `.env` của riêng bạn.

Chạy ứng dụng Streamlit bằng lệnh `streamlit run app.py`

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Data Science khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork repository và gửi pull request với những cải tiến của bạn.
