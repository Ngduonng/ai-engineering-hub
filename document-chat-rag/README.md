<a target="_blank" href="https://lightning.ai/akshay-ddods/studios/rag-using-llama-3-3-by-meta-ai">
  <img src="https://pl-bolts-doc-images.s3.us-east-2.amazonaws.com/app-2/studio-badge.svg" alt="Open In Studio"/>
</a>

# Ứng dụng LLama3.3-RAG

Dự án này tận dụng mô hình Llama 3.3 chạy cục bộ để xây dựng một ứng dụng RAG giúp **trò chuyện với tài liệu của bạn** và sử dụng Streamlit để xây dựng giao diện người dùng.

## Demo

Xem video demo:

[![Watch the video](https://github.com/patchy631/ai-engineering-hub/blob/main/document-chat-rag/resources/thumbnail.png)](https://www.youtube.com/watch?v=ZgNJMWipirk)


## Cài đặt và thiết lập

**Thiết lập Ollama**:
   ```bash
   # setup ollama on linux 
   curl -fsSL https://ollama.com/install.sh | sh
   # pull llama 3.3:70B
   ollama pull llama3.3 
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
   pip install streamlit ollama llama-index-vector-stores-qdrant
   ```

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận miễn phí eBook Data Science** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi đăng ký bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, kiến thức chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork repository và gửi pull request với các cải tiến của bạn.
