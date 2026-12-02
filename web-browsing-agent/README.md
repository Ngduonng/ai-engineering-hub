# Workflow Đa Tác tử (Multi-Agent) Duyệt Web

Chúng ta đang xây dựng một hệ thống tự động hóa trình duyệt đa tác tử chạy cục bộ, được hỗ trợ bởi CrewAI và Stagehand. Hệ thống tận dụng các agent tự chủ để lập kế hoạch, thực thi và tổng hợp các tác vụ tự động hóa web thông qua các truy vấn bằng ngôn ngữ tự nhiên.

Cách thức hoạt động:

1.  **Gửi truy vấn**: Người dùng gửi truy vấn bằng ngôn ngữ tự nhiên mô tả tác vụ tự động hóa trình duyệt mong muốn.
2.  **Lập kế hoạch tác vụ**: Một **Planner Agent** diễn giải truy vấn và tạo ra kế hoạch tự động hóa có cấu trúc, bao gồm URL trang web và mô tả tác vụ.
3.  **Thực thi kế hoạch**: **Browser Automation Agent** thực thi kế hoạch bằng Stagehand Tool, tự động điều hướng các trang web, tương tác với các phần tử và trích xuất nội dung liên quan.
4.  **Tổng hợp phản hồi**: **Synthesis Agent** tiếp nhận đầu ra thô từ giai đoạn thực thi và chuyển đổi thành phản hồi rõ ràng, thân thiện với người dùng.
5.  **Đầu ra cuối cùng**: Người dùng nhận được kết quả hoàn chỉnh chứa kết quả của tác vụ tự động hóa web, chẳng hạn như dữ liệu đã trích xuất hoặc các hành động đã hoàn thành.

Chúng tôi sử dụng:

- [Stagehand](https://docs.stagehand.dev/) cho tự động hóa trình duyệt bằng AI mã nguồn mở
- [CrewAI](https://docs.crewai.com) cho điều phối đa tác tử (multi-agent orchestration)

## Cài đặt

Thực hiện lần lượt từng bước sau:

### Tạo tệp .env

Tạo một tệp `.env` trong thư mục gốc của dự án với nội dung sau:

```env
OPENAI_API_KEY=<your_openai_api_key>
MODEL_API_KEY=<your_openai_api_key>
```

### Tải xuống Ollama

Tải xuống và cài đặt [Ollama](https://ollama.com/download) cho hệ điều hành của bạn. Ollama được dùng để chạy các mô hình ngôn ngữ lớn (LLM) cục bộ.

Ví dụ, trên Linux, bạn có thể dùng lệnh sau:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Tải mô hình cần thiết:

```bash
ollama pull gpt-oss
```

### Cài đặt Playwright

Cài đặt Playwright cho tự động hóa trình duyệt từ trang web chính thức: [Playwright](https://playwright.dev/docs/intro).

### Cài đặt các thư viện phụ thuộc

```bash
uv sync
source .venv/bin/activate
```

Lệnh này sẽ cài đặt toàn bộ các thư viện phụ thuộc cần thiết cho dự án. Ngoài ra, hãy đảm bảo cài đặt các tệp thực thi trình duyệt cần thiết bằng lệnh:

```bash
playwright install
```

## Chạy Workflow Agentic với CrewAI

Để chạy luồng CrewAI, hãy thực thi lệnh sau:

```bash
python flow.py
```

Việc chạy lệnh này sẽ khởi động workflow agentic của CrewAI, đảm nhiệm việc điều phối đa tác tử cho các tác vụ duyệt web sử dụng Stagehand làm công cụ tự động hóa trình duyệt hỗ trợ AI.

## 📬 Cập nhật thông tin mới nhất qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, góc nhìn chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Hãy thoải mái fork kho lưu trữ này và gửi pull request kèm theo các cải tiến của bạn.