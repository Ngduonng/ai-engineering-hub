# Quy trình Xử lý Tài liệu Đẳng cấp Thế giới với Ground X

Ứng dụng này minh họa cách xây dựng một Quy trình Xử lý Tài liệu (Document Processing Pipeline) xử lý các tài liệu phức tạp chứa bảng biểu, hình ảnh minh họa và văn bản dày đặc bằng công nghệ phân tích cú pháp tiên tiến của GroundX. Người dùng có thể tải tài liệu lên và nhận được thông tin chi tiết toàn diện bao gồm văn bản đã trích xuất, phân tích ngữ nghĩa, các điểm nổi bật chính và truy vấn tài liệu tương tác bằng AI.

Chúng tôi sử dụng:

- Ground X cho xử lý tài liệu tiên tiến (SOTA) và phân tích X-Ray
- Streamlit cho giao diện người dùng (UI)
- Ollama để phục vụ LLM cục bộ (local)

---

## Cài đặt và Thiết lập

Đảm bảo bạn đã cài đặt Python 3.8.1 trở lên trên hệ thống.

Cài đặt các thư viện phụ thuộc:

```bash
uv sync
```

Sao chép `.env.example` thành `.env` và cấu hình các biến môi trường sau:

```
GROUNDX_API_KEY=your_groundx_api_key_here
```

```bash
# Install Ollama from https://ollama.ai/
# Pull the required model
ollama pull phi3:mini
# Start Ollama service
ollama serve
```

Chạy ứng dụng Streamlit:

```bash
streamlit run app.py
```

## Cấu trúc dự án

```
groundX-doc-pipeline/
├── app.py                          # Main Streamlit application (uses groundx_utils.py)
├── groundx_utils.py                # Utility functions for Ground X operations
├── .env                            # Environment variables (create from .env.example)
├── file/                           # Folder containing files for running evaluation
└── README.md                       # This file

📁 Evaluation Tools:
├── evaluation_geval.py             # GEval framework evaluation
└── run_evaluation_cli.py           # CLI evaluation runner
```

## Cách sử dụng

1. Tải lên một tài liệu bằng thanh bên (hỗ trợ PDF, PNG, JPG, JPEG, DOCX)
2. Chờ tài liệu được xử lý bởi Ground X
3. Khám phá kết quả phân tích X-Ray trong các tab khác nhau:
   - JSON Output: Dữ liệu phân tích thô
   - Narrative Summary: Các đoạn tóm tắt tường thuật đã trích xuất
   - File Summary: Tổng quan tài liệu
   - Suggested Text: Nội dung được AI gợi ý
   - Extracted Text: Văn bản thô đã trích xuất
   - Keywords: Từ khóa của tài liệu
4. Sử dụng giao diện trò chuyện để đặt câu hỏi về tài liệu của bạn

## Tính năng

Ứng dụng triển khai một Workflow xử lý tài liệu đẳng cấp thế giới:

- **Quản lý Bucket trên Ground X**: Tự động tạo bucket và sắp xếp tài liệu
- **Nạp tài liệu (Document Ingestion)**: Hỗ trợ PDF, tài liệu Word, hình ảnh và nhiều định dạng khác
- **Phân tích X-Ray**: Dữ liệu có cấu trúc phong phú với bản tóm tắt, các đoạn theo trang (page chunks), từ khóa và siêu dữ liệu (metadata)
- **Kỹ thuật ngữ cảnh (Context Engineering)**: Chuẩn bị ngữ cảnh thông minh cho các truy vấn LLM
- **Giao diện trò chuyện AI**: Hỏi đáp tương tác được hỗ trợ bởi LLM cục bộ

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ Sách điện tử Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật những hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn.
