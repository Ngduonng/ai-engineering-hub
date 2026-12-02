# MultiModal RAG với DeepSeek-Janus-Pro

Dự án này triển khai một hệ thống MultiModal RAG với mô hình mới nhất của DeepSeek là Janus-Pro.

Chúng ta sử dụng các công cụ sau:
- DeepSeek-Janus-Pro làm LLM đa phương thức (multi-modal LLM)
- ColPali làm bộ mã hóa thị giác (vision encoder)
- Qdrant làm vector database
- Streamlit làm giao diện web

## Demo

Bản demo của dự án có sẵn bên dưới:

![demo](./video-demo.mp4)

---
## Thiết lập và cài đặt

**Thiết lập Janus**:
```
git clone https://github.com/deepseek-ai/Janus.git
pip install -e ./Janus
```

**Cài đặt thư viện phụ thuộc**:
   Đảm bảo bạn đã cài đặt Python 3.11 trở lên.
   ```bash
   pip install streamlit fastembed flash-attn transformers
   ```

---

## Chạy dự án

Cuối cùng, chạy dự án bằng lệnh sau:

```bash
streamlit run app.py
```


---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận miễn phí eBook Data Science** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi đăng ký bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, kiến thức chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork repository và gửi pull request với các cải tiến của bạn.
