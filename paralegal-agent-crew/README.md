# Trợ lý AI Hỗ trợ Pháp lý (Paralegal AI Assistant)

⚖️ Một trợ lý AI hỗ trợ pháp lý thông minh có khả năng phân tích các tài liệu PDF và cung cấp câu trả lời toàn diện thông qua RAG (Retrieval-Augmented Generation) nâng cao với khả năng tìm kiếm web dự phòng.

## Hướng dẫn Thiết lập

### Yêu cầu tiên quyết
- Python 3.13+
- OpenAI API Key
- Firecrawl API Key (tùy chọn)
- Docker (để tự lưu trữ Milvus)

### Cài đặt

1. **Clone và điều hướng vào dự án:**
   ```bash
   git clone <repository-url>
   cd paralegal-agent-crew
   ```

2. **Thiết lập biến môi trường:**
   ```bash
   cp .env.example .env
   ```
   Chỉnh sửa `.env` và thêm các API Key của bạn:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   FIRECRAWL_API_KEY=your_firecrawl_api_key_here
   ```

3. **Cài đặt các thư viện phụ thuộc bằng UV:**
   ```bash
   uv sync
   ```

### Tùy chọn A: Sử dụng Milvus Cục bộ (Mặc định)
Dự án hoạt động ngay với Milvus nhúng (embedded Milvus) mà không cần cấu hình thêm. Chỉ cần chạy:

```bash
uv run streamlit run app.py
```

### Tùy chọn B: Tự lưu trữ Milvus với Docker

4. **Thiết lập Vector Database Milvus:**
   
   **Thiết lập nhanh (Khuyến nghị):**
   ```bash
   # Download and run Milvus installation script
   curl -sfL https://raw.githubusercontent.com/milvus-io/milvus/master/scripts/standalone_embed.sh -o standalone_embed.sh
   bash standalone_embed.sh start
   ```
   
   **Cách thay thế - Docker Compose:**
   ```bash
   # Download docker-compose file
   wget https://github.com/milvus-io/milvus/releases/download/v2.0.2/milvus-standalone-docker-compose.yml -O docker-compose.yml
   
   # Start Milvus
   docker-compose up -d
   ```

5. **Cập nhật cấu hình cho Milvus bên ngoài:**
   Chỉnh sửa `config/settings.py` để trỏ đến instance Milvus của bạn:
   ```python
   milvus_host: str = "localhost"
   milvus_port: int = 19530
   ```

6. **Chạy ứng dụng:**
   ```bash
   uv run streamlit run app.py
   ```

7. **Mở trình duyệt của bạn và truy cập `http://localhost:8501`**

### Quản lý Milvus
- **Milvus WebUI**: Truy cập tại `http://127.0.0.1:9091/webui/`
- **Dừng Milvus**: `bash standalone_embed.sh stop`
- **Xóa Milvus**: `bash standalone_embed.sh delete`

## Giới thiệu về Dự án

Trợ lý AI hỗ trợ pháp lý này kết hợp nhiều công nghệ để cung cấp khả năng phân tích tài liệu thông minh:

- **Xử lý tài liệu**: Trích xuất và chia đoạn (chunk) các tài liệu PDF để phân tích
- **Vector Database**: Sử dụng Milvus với lượng tử hóa nhị phân (binary quantization) để tìm kiếm độ tương đồng hiệu quả
- **Embeddings**: Mô hình BGE-large-en-v1.5 cho biểu diễn văn bản chất lượng cao
- **Định tuyến thông minh**: Tự động đánh giá chất lượng phản hồi và kích hoạt tìm kiếm web khi cần thiết
- **Tích hợp tìm kiếm web**: Tích hợp Firecrawl để bổ sung ngữ cảnh từ web
- **Quản lý Workflow**: Các Workflow Agentic được hỗ trợ bởi CrewAI để xử lý các truy vấn phức tạp

Hệ thống cung cấp giao diện Streamlit tương tác nơi người dùng có thể tải lên tài liệu PDF, đặt câu hỏi và nhận câu trả lời toàn diện kèm theo trích dẫn và nguồn tham khảo. Hệ thống tự động xác định thời điểm sử dụng tri thức từ tài liệu so với tìm kiếm web để đưa ra câu trả lời chính xác và đầy đủ nhất.
