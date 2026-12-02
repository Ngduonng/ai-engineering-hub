# Agentic RAG cấp doanh nghiệp trên các tài liệu thực tế phức tạp

Dự án sử dụng hệ thống phân tích và truy xuất tài liệu tiên tiến GroundX của EyelevelAI, được tích hợp dưới dạng một công cụ tùy chỉnh với CrewAI.

Trước khi bắt đầu, hãy thử nghiệm nhanh trên tài liệu của riêng bạn [tại đây](https://dashboard.eyelevel.ai/xray)

GroundX cũng có thể được triển khai hoàn toàn tại chỗ (on-premise) với mã nguồn mở, đây là [kho lưu trữ GitHub](https://github.com/eyelevelai/groundx-on-prem) của họ.

Lấy các API key của bạn tại đây.
- [GroundX API keys](https://docs.eyelevel.ai/documentation/fundamentals/quickstart#step-1-getting-your-api-key)
- [SERPER API keys](https://serper.dev/)

### Xem hướng dẫn này trên YouTube
[![Watch this tutorial on YouTube](https://github.com/patchy631/ai-engineering-hub/blob/main/agentic_rag_deepseek/assets/thumbnail.png)](https://www.youtube.com/watch?v=79xvgj4wvHQ)

---
## Cài đặt và Thiết lập

**Thiết lập môi trường**:
- Dán các API key của bạn bằng cách tạo một tệp `.env`
- Tham khảo tệp `.env.example`


**Cài đặt các thư viện phụ thuộc**:
   Đảm bảo bạn đã cài đặt Python 3.11 trở lên.
   ```bash
   pip install groundx crewai crewai-tools
   ```
**Chạy ứng dụng**:
```bash
streamlit run app_deep_seek.py
```

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận ngay một cuốn eBook Khoa học Dữ liệu MIỄN PHÍ** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các hướng dẫn, phân tích chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn.
