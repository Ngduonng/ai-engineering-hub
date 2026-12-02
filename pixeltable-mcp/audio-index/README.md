# Máy chủ MCP Lập chỉ mục Âm thanh (Audio Index) cho Pixeltable

Máy chủ MCP (Model-Client-Protocol) này cung cấp khả năng lập chỉ mục và tìm kiếm âm thanh mạnh mẽ được xây dựng trên Pixeltable SDK. Nó cho phép bạn:

1. Tạo các chỉ mục (index) có thể tìm kiếm cho nội dung âm thanh
2. Chuyển đổi tệp âm thanh thành văn bản bằng mô hình Whisper của OpenAI
3. Thực hiện tìm kiếm ngữ nghĩa trên nội dung âm thanh bằng Embeddings
4. Truy xuất các đoạn âm thanh liên quan dựa trên các truy vấn ngôn ngữ tự nhiên

## Tính năng

- **Phiên âm âm thanh**: Tự động chuyển đổi tệp âm thanh thành văn bản bằng mô hình Whisper của OpenAI
- **Chia đoạn (Chunking)**: Tách âm thanh thành các đoạn dễ quản lý để nâng cao độ chính xác khi tìm kiếm
- **Tách câu**: Chia nhỏ hơn nữa bản phiên âm thành từng câu để truy xuất chi tiết ở mức độ tinh
- **Tìm kiếm ngữ nghĩa**: Sử dụng sentence Embeddings để tìm nội dung dựa trên ý nghĩa, không chỉ dựa vào từ khóa
- **Nhiều chỉ mục**: Tạo và quản lý nhiều chỉ mục âm thanh cho các bộ sưu tập khác nhau

## Thiết lập

### Clone kho lưu trữ
```bash
gh repo clone pixeltable/mcp-server-pixeltable
```

### Thiết lập Docker

#### Xây dựng Docker image
```bash
cd servers/audio-index
docker build -t audio-index-mcp-server .
```

#### Chạy Docker container
```bash
docker run -p 8080:8080 audio-index-mcp-server
```

Lệnh này sẽ khởi động máy chủ MCP trên cổng 8080, cho phép truy cập tại `http://localhost:8080`.


## Thêm công cụ vào Cursor

1. Đi tới cài đặt Cursor MCP
2. Chọn Add MCP > Add Name > Type = 'SSE'
3. Đối với URL, nhập: `http://localhost:8080/sse`

## Các công cụ có sẵn

Máy chủ cung cấp các công cụ sau:

1. **setup_audio_index**: Tạo một chỉ mục âm thanh mới
   - Tham số: `table_name` (tên cho chỉ mục của bạn), `openai_api_key` (cho việc phiên âm bằng Whisper)

2. **insert_audio**: Thêm một tệp âm thanh vào chỉ mục
   - Tham số: `table_name` (chỉ mục sử dụng), `audio_location` (URL hoặc đường dẫn tới tệp âm thanh)

3. **query_audio**: Tìm kiếm nội dung trong một chỉ mục âm thanh
   - Tham số: `table_name` (chỉ mục cần tìm kiếm), `query_text` (truy vấn tìm kiếm của bạn), `top_n` (số lượng kết quả, mặc định=5)

4. **list_tables**: Hiển thị tất cả các chỉ mục âm thanh hiện có


## Yêu cầu

Máy chủ yêu cầu các thư viện phụ thuộc sau:
- pixeltable
- openai-whisper
- sentence-transformers
- mcp
- uvicorn
- starlette
- và các thư viện phụ thuộc khác được liệt kê trong `requirements.txt`
