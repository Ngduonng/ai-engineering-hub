
# Agentic RAG sử dụng CrewAI

Dự án này tận dụng CrewAI để xây dựng một hệ thống Agentic RAG có khả năng tìm kiếm trong tài liệu của bạn và tự động chuyển sang tìm kiếm trên web trong trường hợp không tìm thấy câu trả lời trong tài liệu, đồng thời có tùy chọn sử dụng một trong hai mô hình deep-seek-r1 hoặc llama 3.2 chạy cục bộ. Xem thêm chi tiết trong phần Chạy ứng dụng bên dưới!

Trước đó, hãy đảm bảo bạn đã lấy API Key FireCrawl để tìm kiếm trên web.

**Lấy API Key**:
   - [FireCrawl](https://www.firecrawl.dev/i/api)

### Xem bản demo trên YouTube
[![Watch Demo on YouTube](https://github.com/patchy631/ai-engineering-hub/blob/main/agentic_rag/thumbnail/thumbnail.png)](https://youtu.be/O4yBW_GTRk0)


## Cài đặt và Thiết lập

**Lấy API Key**:
   - [FireCrawl](https://www.firecrawl.dev/i/api)


**Cài đặt các thư viện phụ thuộc**:
   Đảm bảo bạn đã cài đặt Python 3.11 trở lên.
   ```bash
   pip install crewai crewai-tools chonkie[semantic] markitdown qdrant-client fastembed
   ```

**Chạy ứng dụng**:

Để sử dụng deep-seek-rq hãy dùng lệnh ``` streamlit run app_deep_seek.py ```, còn với llama 3.2 hãy dùng lệnh ``` streamlit run app_llama3.2.py ```

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận ngay một cuốn eBook Khoa học Dữ liệu MIỄN PHÍ** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các hướng dẫn, phân tích chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn.
