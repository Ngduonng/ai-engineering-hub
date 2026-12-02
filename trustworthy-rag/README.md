# RAG Đáng tin cậy trên tài liệu phức tạp sử dụng TLM và LlamaParse

Dự án này sử dụng mô hình ngôn ngữ đáng tin cậy từ Cleanlab (TLM) cung cấp điểm số độ tin cậy (confidence score) và lý giải cho đầu ra được tạo. Dự án cũng sử dụng [LlamaParse](https://docs.cloud.llamaindex.ai/llamacloud/getting_started/api_key) để phân tích các tài liệu phức tạp sang định dạng markdown sạch, sẵn sàng cho LLM.

Trước khi bắt đầu, hãy lấy API key của bạn cho LlamaParse và TLM

- [LlamaParse API Key](https://docs.cloud.llamaindex.ai/llamacloud/getting_started/api_key)
- [Cleanlab TLM API Key](https://tlm.cleanlab.ai/)

---
## Cài đặt và Thiết lập

**Thiết lập Môi trường**:
- Dán các API key của bạn bằng cách tạo một tệp `.env`
- Tham khảo tệp `.env.example`


**Cài đặt các thư viện phụ thuộc**:
   Đảm bảo bạn đã cài đặt Python 3.11 trở lên.
   ```bash
   pip install llama-index-llms-cleanlab llama-index llama-index-embeddings-huggingface
   ```
**Chạy ứng dụng**:
```bash
   streamlit run app.py
```

---

## 📬 Cập nhật thông tin mới nhất qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, góc nhìn chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork kho lưu trữ này và gửi pull request kèm theo các cải tiến của bạn.