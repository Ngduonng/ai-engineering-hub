# MultiModal RAG với ColiVara và DeepSeek-Janus-Pro

Dự án này triển khai một hệ thống MultiModal RAG với mô hình mới nhất của DeepSeek là Janus-Pro cùng ColiVara.

Chúng tôi sử dụng các công cụ sau:
- DeepSeek-Janus-Pro làm LLM đa phương thức (multi-modal LLM).
- [ColiVara](https://colivara.com/) để hiểu và truy xuất tài liệu đạt chuẩn SOTA.
- [Firecrawl](https://www.firecrawl.dev/i/api) để thu thập dữ liệu web.
- Streamlit làm giao diện web.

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

**Lấy các API Key**:
- [ColiVara](https://colivara.com/) để hiểu và truy xuất tài liệu đạt chuẩn SOTA.
- [Firecrawl](https://www.firecrawl.dev/i/api) để thu thập dữ liệu web.

Tạo tệp `.env` và lưu các khóa như sau:
```python
COLIVARA_API_KEY="<COLIVARA-API-KEY>"
FIRECRAWL_API_KEY="<FIRECRAWL-API-KEY>"
```


**Cài đặt các Dependency**:
   Đảm bảo bạn đã cài đặt Python 3.11 trở lên.
   ```bash
   pip install streamlit-pdf-viewer colivara-py streamlit fastembed flash-attn transformers
   ```

---

## Chạy dự án

Cuối cùng, chạy dự án bằng lệnh sau:

```bash
streamlit run app.py
```


---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, góc nhìn chuyên sâu mới nhất và các tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn.
