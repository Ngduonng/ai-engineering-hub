# FireCrawl Agentic RAG Workflow

Dự án này triển khai một hệ thống RAG (Retrieval-Augmented Generation) thông minh sử dụng FireCrawl cho khả năng tìm kiếm web và LlamaIndex để xử lý tài liệu. Hệ thống kết hợp truy xuất tài liệu với tìm kiếm web nhằm cung cấp câu trả lời toàn diện và chính xác cho các truy vấn của người dùng.

## Tính năng

- **Tải lên & Xử lý tài liệu**: Tải lên tài liệu PDF để lập chỉ mục (indexing) thông minh
- **Corrective RAG Workflow**: Workflow nâng cao kết hợp truy xuất tài liệu với tìm kiếm web
- **Tích hợp FireCrawl**: Khả năng tìm kiếm web theo thời gian thực để tăng cường thu thập thông tin
- **Giao diện Streamlit**: Giao diện web thân thiện với người dùng để tải lên tài liệu và trò chuyện
- **Hỗ trợ nhiều LLM**: Tương thích với OpenAI, Ollama, LMStudio và các nhà cung cấp LLM khác
- **Lưu trữ Vector**: Sử dụng Milvus để lưu trữ và truy xuất tài liệu hiệu quả
- **Lọc mức độ liên quan**: Lọc thông minh các tài liệu được truy xuất để tăng độ chính xác

## Ngăn xếp công nghệ (Tech Stack)

- **LlamaIndex**: Framework RAG cốt lõi để xử lý và truy xuất tài liệu
- **FireCrawl**: API thu thập dữ liệu (web scraping) và tìm kiếm web để cập nhật thông tin thời gian thực
- **Streamlit**: Giao diện ứng dụng web
- **Milvus**: Vector Database để lưu trữ tài liệu
- **FastEmbed**: Các mô hình Embedding hiệu suất cao
- **OpenAI/Litellm**: Tích hợp LLM để sinh văn bản

## Yêu cầu tiên quyết

- Python 3.11 trở lên
- FireCrawl API Key
- OpenAI API Key (hoặc nhà cung cấp LLM khác)
- Đủ dung lượng đĩa để lưu trữ tài liệu và bộ nhớ đệm (cache)

## Cài đặt và Thiết lập

### 1. Lấy FireCrawl API Key
- Truy cập [FireCrawl](https://firecrawl.dev/) và đăng ký tài khoản
- Tạo một API Key từ trang quản trị (dashboard) của bạn
- Lưu khóa này vào biến môi trường của bạn

### 2. Lấy OpenAI API Key
- Truy cập [OpenAI Platform](https://platform.openai.com/) và tạo tài khoản
- Tạo một API Key
- Lưu khóa này vào biến môi trường của bạn

### 3. Cài đặt các thư viện phụ thuộc

Sử dụng pip:
```bash
pip install -r requirements.txt
```

Sử dụng uv (khuyên dùng):
```bash
uv sync
```

### 4. Thiết lập môi trường
Tạo tệp `.env` ở thư mục gốc của dự án:
```bash
FIRECRAWL_API_KEY="your_firecrawl_api_key_here"
OPENAI_API_KEY="your_openai_api_key_here"
```

## Chạy dự án

### Tùy chọn 1: Ứng dụng Streamlit (Khuyên dùng)
```bash
streamlit run app.py
```

### Tùy chọn 2: Khởi động Server
```bash
python start_server.py
```

### Tùy chọn 3: Jupyter Notebook
```bash
jupyter notebook
```

## Cách thức hoạt động

1. **Tải lên tài liệu**: Người dùng tải lên tài liệu PDF thông qua giao diện Streamlit
2. **Xử lý tài liệu**: Tài liệu được xử lý, tạo Embedding và lưu trữ trong Vector Database
3. **Xử lý truy vấn**: Truy vấn của người dùng được xử lý thông qua Corrective RAG Workflow
4. **Truy xuất**: Các tài liệu liên quan được truy xuất từ Vector Store
5. **Tìm kiếm web**: Nếu cần thiết, FireCrawl sẽ thực hiện tìm kiếm web để bổ sung thông tin
6. **Sinh câu trả lời**: LLM tạo câu trả lời toàn diện bằng cách sử dụng cả nội dung tài liệu và nội dung web
7. **Lọc mức độ liên quan**: Kết quả được lọc theo mức độ liên quan để đảm bảo độ chính xác

## Kiến trúc Workflow

Corrective RAG Workflow bao gồm một số bước chính:

![Workflow Architecture](assets/animation.gif)

- **Start Event**: Khởi tạo Workflow với truy vấn của người dùng
- **Retrieve**: Truy xuất các tài liệu liên quan từ Vector Store
- **Web Search**: Thực hiện tìm kiếm web bằng FireCrawl khi cần thiết
- **Query Processing**: Kết hợp kết quả từ tài liệu và tìm kiếm web
- **Answer Generation**: Tạo phản hồi cuối cùng bằng LLM


## Cấu trúc dự án

```
firecrawl-agent/
├── app.py                 # Main Streamlit application
├── workflow.py            # Corrective RAG workflow implementation
├── start_server.py        # Server startup script
├── pyproject.toml         # Project dependencies and configuration
├── requirements.txt       # Python package requirements
├── assets/                # Images and animations
├── hf_cache/             # HuggingFace model cache
└── README.md             # This file
```

## 🔑 Cấu hình

Hệ thống hỗ trợ nhiều tùy chọn cấu hình khác nhau:

- **Mô hình LLM**: OpenAI GPT-4, các mô hình Ollama, LMStudio, v.v.
- **Mô hình Embedding**: Các mô hình FastEmbed (mặc định: `BAAI/bge-large-en-v1.5`)
- **Vector Store**: Milvus
- **Thiết lập Timeout**: Có thể cấu hình thời gian chờ thực thi Workflow
- **Thiết lập Cache**: Lưu bộ nhớ đệm mô hình HuggingFace và tài liệu

## 🚨 Khắc phục sự cố

### Các vấn đề thường gặp

1. **Lỗi API Key**: Đảm bảo FireCrawl API Key và OpenAI API Key của bạn được thiết lập chính xác
2. **Vấn đề bộ nhớ**: Các tài liệu lớn có thể cần nhiều bộ nhớ hơn; hãy cân nhắc chia nhỏ tài liệu (chunking)
3. **Lỗi Timeout**: Tăng thời gian chờ cho các truy vấn phức tạp
4. **Vấn đề Vector Store**: Xóa các thư mục lưu trữ nếu cơ sở dữ liệu gặp lỗi hỏng dữ liệu

### Chế độ Debug
Bật ghi log gỡ lỗi (debug logging) bằng cách thiết lập chế độ `verbose` khi khởi tạo Workflow:
```python
workflow = CorrectiveRAGWorkflow(
    index=index,
    firecrawl_api_key=api_key,
    verbose=True,  # Enable debug logging
    llm=llm
)
```

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng gửi pull request. Đối với các thay đổi lớn, hãy mở issue trước để thảo luận về những gì bạn muốn thay đổi.

## Giấy phép

Dự án này được cấp phép theo Giấy phép MIT - xem tệp LICENSE để biết thêm chi tiết.

## Lời cảm ơn

- [LlamaIndex](https://github.com/run-llama/llama_index) cho framework RAG
- [Beam](https://github.com/beam-cloud/beta9/) cho việc triển khai
- [FireCrawl](https://firecrawl.dev/) cho khả năng thu thập dữ liệu web
- [Streamlit](https://streamlit.io/) cho giao diện web
- [Milvus](https://milvus.io/) cho lưu trữ vector
