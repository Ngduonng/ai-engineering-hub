# Bản sao NotebookLM
Trong dự án này, chúng tôi xây dựng một phiên bản triển khai mã nguồn mở của Google NotebookLM, giúp căn cứ các phản hồi của AI trên tài liệu của bạn kèm theo trích dẫn chính xác. Dự án được xây dựng bằng các công nghệ AI hiện đại bao gồm RAG (Retrieval-Augmented Generation), Vector Database và bộ nhớ hội thoại.

## Tổng quan

NotebookLM Clone là một trợ lý AI gắn kết với tài liệu cho phép bạn:

- Tải lên và xử lý nhiều loại tài liệu khác nhau (PDF, văn bản, âm thanh, video YouTube, trang web)
- Đặt câu hỏi và nhận câu trả lời có trích dẫn, có thể kiểm chứng
- Duy trì ngữ cảnh hội thoại một cách thông minh qua nhiều phiên làm việc
- Tạo podcast AI từ tài liệu của bạn
- Giao diện web gọn gàng và trực quan lấy cảm hứng từ NotebookLM

### Ngăn xếp công nghệ

- PyMuPDF để phân tích tài liệu phức tạp với hỗ trợ PDF, TXT và Markdown.
- AssemblyAI để chuyển đổi âm thanh thành văn bản kèm phân tách người nói (speaker diarization).
- Firecrawl để thu thập (scrape) và trích xuất nội dung từ các trang web.
- Vector Database Milvus để tìm kiếm ngữ nghĩa hiệu quả.
- Đồ thị tri thức theo thời gian (temporal knowledge graphs) của Zep làm lớp bộ nhớ.
- Kokoro làm mô hình Text-to-Speech mã nguồn mở.
- Streamlit cho giao diện web tương tác.

### Giao diện NotebookLM

- Thiết kế lấy cảm hứng từ NotebookLM: Bố cục ba khung (Three-Panel Layout) gồm bảng nguồn tài liệu, giao diện trò chuyện và các tính năng studio.
- Thêm tài liệu của bạn thông qua bảng Tải lên (Upload).
- Trích dẫn nguồn tương tác kèm metadata chi tiết trong các phản hồi trò chuyện.
- Tạo Podcast: Tạo podcast AI với tính năng sinh kịch bản và TTS đa người nói.

## Kiến trúc

![architecture-diagram](assets/flow-diagram.jpg)

## Luồng dữ liệu
1. Nạp tài liệu: Người dùng tải lên tệp PDF, âm thanh, video, văn bản hoặc URL web
2. Xử lý: Trích xuất nội dung kèm theo metadata (số trang, dấu thời gian và các metadata khác)
3. Chia đoạn (Chunking): Văn bản được chia thành các đoạn chồng lấn nhau để bảo toàn ngữ cảnh
4. Embedding: Các đoạn văn bản được chuyển đổi thành biểu diễn vector
5. Lưu trữ: Các vector được lưu trong Milvus kèm theo metadata trích dẫn
6. Truy vấn: Người dùng đặt câu hỏi → Truy vấn được nhúng (embedded) → Tìm kiếm ngữ nghĩa
7. Truy xuất: Truy xuất top-k đoạn liên quan nhất kèm theo metadata
8. Sinh câu trả lời: Agent tạo ra phản hồi có trích dẫn bằng bộ nhớ
9. Bộ nhớ: Cuộc hội thoại được lưu vào Zep để làm ngữ cảnh cho tương lai

## Cài đặt & Thiết lập

**Yêu cầu tiên quyết**: Python 3.11
    
1. **Cài đặt các thư viện phụ thuộc:**
    Trước tiên, cài đặt `uv` và thiết lập môi trường:
    ```bash
    # MacOS/Linux
    curl -LsSf https://astral.sh/uv/install.sh | sh

    # Windows
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```

    Cài đặt các thư viện phụ thuộc:
    ```bash
    # Create a new directory for our project
    uv init notebook-lm
    cd notebook-lm

    # Create virtual environment and activate it
    uv venv
    source .venv/bin/activate  # MacOS/Linux

    .venv\Scripts\activate     # Windows

    # Install dependencies
    uv sync

    # Additional steps (recommended)
    uv add -U yt-dlp           # for latest version
    uv pip install pip         # pip for TTS model dependencies
    ```

2. **Thiết lập biến môi trường:**
   Tạo một tệp `.env` với các API Key của bạn theo mẫu trong tệp `.env.example`:
   ```env
   OPENAI_API_KEY=<YOUR_OPENAI_API_KEY>
   ASSEMBLYAI_API_KEY=<YOUR_ASSEMBLYAI_API_KEY>
   FIRECRAWL_API_KEY=<YOUR_FIRECRAWL_API_KEY>
   ZEP_API_KEY=<YOUR_ZEP_API_KEY>
   ```

   Lấy API Key tại đây:
   - [Assembly AI →](https://www.assemblyai.com/)
   - [Zep AI →](https://www.getzep.com/)
   - [Firecrawl →](https://www.firecrawl.dev/)
   - [OpenAI →](https://openai.com)


## Cách sử dụng
Chạy ứng dụng web
```python
uv run app.py or streamlit run app.py
```
Ứng dụng sẽ mở tại `http://localhost:8501`

![app UI](assets/app-UI.png)


## Cấu trúc dự án
```
├── 📂 src/                            # Main source code
│   ├── 📂 audio_processing/           # Audio transcription and processing
│   │   ├── 🎵 audio_transcriber.py    # AssemblyAI audio transcription
│   │   └── 🎥 youtube_transcriber.py  # YouTube video transcription
│   │
│   ├── 📂 document_processing/        # Document parsing and chunking
│   │   └── 📄 doc_processor.py
│   │
│   ├── 📂 embeddings/                 # Vector embeddings generation
│   │   └── 🧠 embedding_generator.py
│   │
│   ├── 📂 generation/                 # RAG pipeline and response generation
│   │   └── 🤖 rag.py
│   │
│   ├── 📂 memory/                     # Conversation memory management
│   │   └── 🧠 memory_layer.py         # Zep memory integration
│   │
│   ├── 📂 podcast/                    # Podcast generation system
│   │   ├── 📝 script_generator.py     # Podcast script generation
│   │   └── 🎙️ text_to_speech.py       # TTS audio generation
│   │
│   ├── 📂 vector_database/            # Vector storage and search
│   │   └── 🗄️ milvus_vector_db.py
│   │
│   └── 📂 web_scraping/               # Web content extraction
│       └── 🌐 web_scraper.py          # FireCrawl web scraping
│
├── 📂 tests/                          # Pipeline integration tests
├── 📂 data/                           # Sample documents
├── 📂 notebooks/                      # Walkthrough notebook
├── 📂 outputs/                        # Generated content
├── 📂 assets/                         # Sample images
│
├── 📱 app.py                          # Main Streamlit application
├── 📋 pyproject.toml                  # Project configuration and dependencies
├── 📋 uv.lock                         # UV lock file
├── 🐍 .python-version                 # Python version specification
├── 📝 .env.example                    # Example configuration file
├── 📝 README.md                       # Project documentation
```

## Tính năng chính

- **Ưu tiên trích dẫn (Citation-First)**: Mọi luận điểm đều được chứng minh bằng các nguồn cụ thể kèm số trang và tài liệu tham khảo giống như NotebookLM gốc.
- **Hỗ trợ bộ nhớ (Memory-Powered)**: Sử dụng đồ thị tri thức theo thời gian để ghi nhớ ngữ cảnh và tùy chọn trong suốt cuộc hội thoại.
- **Hỗ trợ đa định dạng**: Xử lý liền mạch tệp PDF, tệp văn bản, bản ghi âm, video YouTube và nội dung web.
- **Truy xuất hiệu quả**: Tất cả các đoạn liên quan đều được truy xuất thông minh cùng với metadata trích dẫn.
- **Tạo Podcast AI**: Chuyển đổi tài liệu thành các cuộc trò chuyện podcast đa người nói hấp dẫn.

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận miễn phí một cuốn eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request với các cải tiến của bạn.
