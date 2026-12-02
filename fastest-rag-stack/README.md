# Ứng dụng LLama3.3-RAG

Dự án này xây dựng stack nhanh nhất để tạo ứng dụng RAG giúp **trò chuyện với tài liệu của bạn**.
Chúng ta sử dụng:
- SambaNova làm công cụ suy luận (inference engine) cho Llama 3.3.
- Llama index để điều phối ứng dụng RAG.
- Qdrant VectorDB để lưu trữ các embeddings.
- Streamlit để xây dựng giao diện người dùng (UI).

## Cài đặt và thiết lập

**Thiết lập SambaNova**:

Lấy API key từ [SambaNova](https://sambanova.ai/) và thiết lập vào file `.env` như sau:

```bash
SAMBANOVA_API_KEY=<YOUR_SAMBANOVA_API_KEY> 
```

**Thiết lập Qdrant VectorDB**
   ```bash
   docker run -p 6333:6333 -p 6334:6334 \
   -v $(pwd)/qdrant_storage:/qdrant/storage:z \
   qdrant/qdrant
   ```

**Cài đặt thư viện phụ thuộc**:
   Đảm bảo bạn đã cài đặt Python 3.11 trở lên.
   ```bash
   pip install streamlit llama-index-vector-stores-qdrant llama-index-llms-sambanovasystems sseclient-py
   ```

**Chạy ứng dụng**:

   Chạy ứng dụng bằng lệnh sau:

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
