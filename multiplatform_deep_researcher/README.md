# Trình nghiên cứu chuyên sâu đa nền tảng

Chúng tôi đang xây dựng một trình nghiên cứu chuyên sâu đa tác tử (multi-agent), đa nền tảng được hỗ trợ bởi MCP, có khả năng thực hiện tìm kiếm web chuyên sâu bằng [Brightdata's](https://brightdata.com/ai/mcp-server) (Web MCP server), với các agent được điều phối thông qua CrewAI.

Chúng tôi sử dụng:

- [Brightdata](https://brightdata.com/ai/mcp-server) (Web MCP server)
- [CrewAI](https://docs.crewai.com/) (Thiết kế Agentic)
- [Ollama](https://ollama.com/) để phục vụ LLM cục bộ
- [Streamlit](https://streamlit.io/) để đóng gói logic vào một giao diện tương tác

## Thiết lập

Làm theo từng bước sau đây:

### Tạo tệp .env

Tạo một tệp `.env` trong thư mục gốc của dự án với nội dung sau:

```env
OPENAI_API_KEY=<your_openai_api_key>
BRIGHT_DATA_API_TOKEN=<your_bright_data_api_token>
```

### Tải xuống Ollama

Tải xuống và cài đặt [Ollama](https://ollama.com/download) cho hệ điều hành của bạn. Ollama được sử dụng để chạy các mô hình ngôn ngữ lớn cục bộ.

Ví dụ, trên Linux, bạn có thể sử dụng lệnh sau:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Tải mô hình cần thiết về:

```bash
ollama pull gpt-oss
```

### Cài đặt các thư viện phụ thuộc

```bash
uv sync
source .venv/bin/activate
```

Lệnh này sẽ cài đặt tất cả các thư viện phụ thuộc cần thiết cho dự án.

## Chạy Workflow Agentic của CrewAI

Để chạy luồng CrewAI, hãy thực thi lệnh sau:

```bash
python flow.py
```

Việc chạy lệnh này sẽ khởi động Workflow Agentic của CrewAI, xử lý việc điều phối đa tác tử để nghiên cứu web chuyên sâu bằng Web MCP server của Brightdata.

## Chạy giao diện Streamlit

Để chạy giao diện Streamlit, hãy thực thi lệnh sau:

```bash
streamlit run app.py
```

Việc chạy lệnh này sẽ khởi động giao diện Streamlit, cho phép bạn tương tác với ứng dụng nghiên cứu chuyên sâu thông qua giao diện web thân thiện với người dùng. Kiểm tra đầu ra trong terminal để lấy URL cục bộ truy cập giao diện trên trình duyệt web của bạn. Truy cập URL được cung cấp (thường là `http://localhost:8501`) để mở ứng dụng Streamlit.

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận miễn phí một cuốn eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ này và gửi pull request với các cải tiến của bạn.
