# RAG trên tệp âm thanh sử dụng AssemblyAI

Dự án này xây dựng một ứng dụng RAG trên các tệp âm thanh.
Chúng tôi sử dụng:
- AssemblyAI để tạo bản chép lời (transcript) từ các tệp âm thanh.
- LlamaIndex để điều phối ứng dụng RAG.
- Qdrant VectorDB để lưu trữ các Embedding.
- Streamlit để xây dựng giao diện người dùng (UI).

Dưới đây là bản demo:

[Video demo](demo.mp4)

## Cài đặt và thiết lập

**Thiết lập AssemblyAI**:

Lấy API Key từ [AssemblyAI](http://bit.ly/4bGBdux) và thiết lập trong tệp `.env` như sau:

```bash
ASSEMBLYAI_API_KEY=<YOUR_API_KEY> 
```

**Thiết lập SambaNova**:

Lấy API Key từ [SambaNova](https://sambanova.ai/) và thiết lập trong tệp `.env` như sau:

```bash
SAMBANOVA_API_KEY=<YOUR_SAMBANOVA_API_KEY> 
```

Lưu ý: Thay vì SambaNova, bạn cũng có thể sử dụng Ollama.

**Thiết lập Qdrant VectorDB**
   ```bash
   docker run -p 6333:6333 -p 6334:6334 \
   -v $(pwd)/qdrant_storage:/qdrant/storage:z \
   qdrant/qdrant
   ```

**Cài đặt các Dependency**:
   Đảm bảo bạn đã cài đặt Python 3.11 trở lên.
   ```bash
   pip install streamlit assemblyai llama-index-vector-stores-qdrant llama-index-llms-sambanovasystems sseclient-py
   ```

**Chạy ứng dụng**:

   Chạy ứng dụng bằng lệnh sau:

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
