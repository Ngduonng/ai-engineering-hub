# Hệ thống Agentic RAG Đa phương thức

Ứng dụng này triển khai một hệ thống Retrieval-Augmented Generation (RAG) kết hợp chuyển đổi âm thanh thành văn bản, lưu trữ Vector Database và CrewAI Flows để điều phối quá trình xử lý. Hệ thống cho phép người dùng nạp dữ liệu đa phương thức (âm thanh, văn bản) vào Vector Database và sau đó truy vấn bằng giọng nói.

Chúng tôi sử dụng:
- CrewAI Flows để điều phối quá trình xử lý
- AssemblyAI để chuyển đổi âm thanh thành văn bản
- Milvus để lưu trữ Vector Database
- OpenAI cho Embeddings và LLM

---
## Thiết lập và Cài đặt

Đảm bảo bạn đã cài đặt Python 3.10 trở lên trên hệ thống.

Cài đặt các thư viện phụ thuộc:
```bash
pip install -r requirements.txt
```

Khởi động Milvus bằng Docker:
```bash
docker-compose up -d
```

Sao chép `.env.example` thành `.env` và cấu hình các biến môi trường sau:
```
ASSEMBLYAI_API_KEY=your_assemblyai_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
```

Chạy ứng dụng:
```bash
python main.py
```

## Cách sử dụng

1. **Nạp dữ liệu**: Đặt dữ liệu của bạn (âm thanh, tệp văn bản) vào thư mục `data/`
2. **Thiết lập hệ thống**: Hệ thống tự động xử lý và lưu trữ dữ liệu vào Vector Database
3. **Đầu vào giọng nói**: Ghi âm truy vấn giọng nói của bạn bằng micro
4. **Phiên âm âm thanh**: AssemblyAI chuyển đổi giọng nói của bạn thành văn bản
5. **Tìm kiếm vector**: OpenAI tạo Embeddings và tìm kiếm trong Vector Database Milvus
6. **Research Agent**: CrewAI Research Agent phân tích kết quả tìm kiếm và tìm thông tin liên quan
7. **Response Agent**: CrewAI Response Agent tổng hợp thông tin thành câu trả lời toàn diện
8. **Phản hồi cuối cùng**: Xem phản hồi do agent tạo ra dựa trên cơ sở tri thức của bạn

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận miễn phí một cuốn eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request với các cải tiến của bạn.
