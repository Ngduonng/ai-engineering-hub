# Context Engineering với [Pixeltable](https://pixeltable.com/)

Dự án này minh họa **Context Engineering** — một cách tiếp cận tinh vi để xây dựng các hệ thống AI có khả năng quản lý và khai thác ngữ cảnh từ nhiều nguồn một cách thông minh. Bản demo trình diễn cách kết hợp Retrieval Augmented Generation (RAG), gọi công cụ (tool calling) và quản lý bộ nhớ (memory management) nâng cao để tạo ra các AI Agent nhận thức được ngữ cảnh, có thể trả lời câu hỏi chính xác dựa trên cả tri thức bên ngoài lẫn lịch sử hội thoại.

![Context Engineering Pipeline](assets/context_engineering_pipeline.jpg)

Cách thức hoạt động:

1.  **Nạp tài liệu (Document Ingestion)**: Các tài liệu tài chính được tải vào cơ sở dữ liệu Pixeltable và tự động chia nhỏ (chunking) để truy xuất hiệu quả.
2.  **Thiết lập RAG**: Tài liệu được tạo Embedding bằng các mô hình sentence transformer và lập chỉ mục để tìm kiếm ngữ nghĩa, giúp hệ thống tìm được thông tin liên quan từ các tệp PDF.
3.  **Tích hợp công cụ (Tool Integration)**: Các công cụ tùy chỉnh được tạo cho việc tìm kiếm tài liệu (RAG) và các API bên ngoài (máy chủ MCP), mở rộng năng lực của Agent vượt ra ngoài việc sinh văn bản.
4.  **Tạo Agent**: Một AI Agent được cấu hình với các công cụ này cùng một system prompt định hướng hành vi để đưa ra câu trả lời có nhận thức ngữ cảnh.
5.  **Quản lý bộ nhớ (Memory Management)**: Hệ thống triển khai cả bộ nhớ ngắn hạn (lịch sử hội thoại) và bộ nhớ dài hạn (Vector Database) để lưu trữ ngữ cảnh bền vững và có thể tìm kiếm được.
6.  **Context Engineering**: Nhiều nguồn ngữ cảnh (đầu ra từ công cụ, lịch sử trò chuyện, bộ nhớ dài hạn) được kết hợp và tóm tắt thông minh để nằm gọn trong ngân sách Token.
7.  **Sinh phản hồi (Response Generation)**: Một Agent phản hồi chuyên biệt tổng hợp tất cả các nguồn ngữ cảnh thành câu trả lời chính xác, hữu ích đồng thời tuân thủ thứ tự ưu tiên của các nguồn thông tin.

Chúng tôi sử dụng:

- [Pixeltable](https://docs.pixeltable.com) cho hạ tầng dữ liệu AI
- [Pixelagent](https://github.com/pixeltable/pixelagent) cho các Agent có trạng thái (stateful agents)

## Thiết lập

Thực hiện lần lượt các bước sau:

### Cài đặt các Dependency

```bash
uv sync
```

## Chạy Notebook

Vui lòng tham khảo notebook `context_engineering_notebook.ipynb` để xem hướng dẫn chi tiết và mã nguồn đầy đủ nhằm xây dựng Context Engineering Pipeline bằng [hệ sinh thái Pixeltable](https://pixeltable.com/).

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, góc nhìn chuyên sâu mới nhất và các tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ này và gửi pull request kèm theo các cải tiến của bạn.
