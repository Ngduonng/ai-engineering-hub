# Database Memory Agent

Chúng ta đang xây dựng một Database Memory Agent có khả năng RAG (Retrieval Augmented Generation) tích hợp MongoDB Atlas Vector Search để truy xuất tài liệu theo ngữ nghĩa, Voyage AI cho embeddings và OpenAI cho các phản hồi thông minh. Agent sử dụng các công cụ (tìm kiếm vector và máy tính) để trả lời câu hỏi từ tài liệu đã tải lên và thực hiện các phép tính, với bộ nhớ nhận biết ngữ cảnh xuyên suốt các cuộc hội thoại.

Chúng ta sử dụng:

- [MongoDB Atlas Vector Search](https://www.mongodb.com/products/platform/atlas-vector-search) để tìm kiếm ngữ nghĩa và lưu trữ tài liệu
- [Voyage AI](https://www.voyageai.com/) để tạo embeddings (mô hình `voyage-3-large`)
- [OpenAI](https://openai.com/) cho phản hồi LLM (`gpt-4o`)
- [Streamlit](https://streamlit.io/) để đóng gói logic vào một giao diện người dùng tương tác

## Thiết lập

### Điều kiện tiên quyết

Bạn cần có những thành phần sau:

- Một trong các loại cluster MongoDB sau:

  - Một [Atlas cluster](https://www.mongodb.com/docs/atlas/tutorial/create-new-cluster/) chạy MongoDB phiên bản 6.0.11, 7.0.2 trở lên. Đảm bảo địa chỉ IP (địa chỉ Giao thức Internet) của bạn được thêm vào [danh sách truy cập](https://www.mongodb.com/docs/atlas/security/ip-access-list/) của dự án Atlas.

  - Một bản triển khai Atlas cục bộ được tạo bằng Atlas CLI. Để tìm hiểu thêm, xem [Create a Local Atlas Deployment](https://www.mongodb.com/docs/atlas/cli/current/atlas-cli-deploy-local/).

  - Một cluster MongoDB Community hoặc Enterprise đã cài đặt [Search and Vector Search](https://www.mongodb.com/docs/manual/administration/install-community/#std-label-community-search-deploy).

- Một Voyage AI API key.

- Một OpenAI API key.

### Cấu hình biến môi trường

Sao chép `.env.example` sang `.env` và cấu hình các biến môi trường sau:

```env
MONGODB_URI="<mongodb-connection-string>"
VOYAGE_API_KEY="<your-voyage-api-key>"
OPENAI_API_KEY="<your-openai-api-key>"
```

Thay thế `<mongodb-connection-string>` bằng chuỗi kết nối cho Atlas cluster hoặc bản triển khai Atlas cục bộ của bạn.

**Atlas Cluster:**

Chuỗi kết nối của bạn nên sử dụng định dạng sau:

```
mongodb+srv://<db_username>:<db_password>@<clusterName>.<hostname>.mongodb.net
```

Để tìm hiểu thêm, xem [Connect to a Cluster via Drivers](https://www.mongodb.com/docs/atlas/driver-connection/).

**Cục bộ hoặc tự vận hành (Self-Managed):**

Chuỗi kết nối của bạn nên sử dụng định dạng sau:

```
mongodb://localhost:<port-number>/?directConnection=true
```

Để tìm hiểu thêm, xem [Connection Strings](https://www.mongodb.com/docs/manual/reference/connection-string/).

### Cài đặt thư viện phụ thuộc

```bash
uv sync
```

### Chạy ứng dụng

Chạy ứng dụng bằng lệnh:

```bash
streamlit run app.py
```

Hoặc sử dụng phiên bản CLI:

```bash
python main.py
```

[Lấy Voyage AI API key của bạn tại đây](https://dashboard.voyageai.com/)

[Lấy OpenAI API key của bạn tại đây](https://platform.openai.com/api-keys)

## Cấu trúc dự án

```
database-memory-agent/
├── .env                 # Environment variables (create from .env.example)
├── config.py            # MongoDB and API configuration
├── ingest_data.py       # PDF ingestion and vector index creation
├── tools.py             # Agent tools (vector search, calculator)
├── memory.py            # Chat history storage
├── planning.py          # Agent planning and response generation
├── app.py              # Streamlit web application
├── main.py             # CLI application
├── pyproject.toml      # Project dependencies
└── README.md           # This file
```

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận miễn phí eBook Data Science** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi đăng ký bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, kiến thức chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Hãy thoải mái fork repository này và gửi pull request với các cải tiến của bạn.
