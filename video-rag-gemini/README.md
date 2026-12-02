# 🎬 Video RAG với Gemini

Một bản demo Streamlit cho phép bạn tải video lên và trò chuyện với nội dung video đó bằng Gemini AI của Google với khả năng đa phương thức (multimodal).

## Tính năng

- 📹 **Tải Video lên**: Hỗ trợ nhiều định dạng video (MP4, AVI, MOV, MKV, WEBM)
- 🤖 **Trò chuyện với AI**: Đặt câu hỏi về nội dung video của bạn bằng khả năng hiểu video nâng cao của Gemini
- 💬 **Giao diện Tương tác**: Giao diện trò chuyện gọn gàng với phản hồi streaming
- 🔄 **Quản lý Phiên (Session)**: Duy trì lịch sử trò chuyện và ngữ cảnh video
- ⚡ **Xử lý theo Thời gian thực**: Tải lên và xử lý video kèm phản hồi tiến độ trực tiếp

## Cài đặt

1. **Cài đặt các thư viện phụ thuộc**
   ```bash
   pip install -r requirements.txt
   ```

2. **Lấy Gemini API Key**
   - Truy cập [Google AI Studio](https://aistudio.google.com/app/apikey)
   - Tạo một API key mới
   - Giữ key an toàn - bạn sẽ nhập nó vào trong ứng dụng

3. **Chạy Ứng dụng**
   ```bash
   streamlit run app.py
   ```

## Hướng dẫn sử dụng

1. **Nhập API Key**: Nhập Gemini API key của bạn vào thanh bên
2. **Tải Video lên**: Chọn một tệp video (các định dạng được hỗ trợ liệt kê ở trên)
3. **Chờ Xử lý**: Video sẽ được tải lên và xử lý bởi Gemini
4. **Bắt đầu Trò chuyện**: Đặt câu hỏi về nội dung video của bạn!

## Câu hỏi mẫu

- "What is happening in this video?"
- "Summarize the main events"
- "Who are the people in this video?"
- "What objects can you see?"
- "Describe the setting and environment"
- "What actions are taking place?"

## Chi tiết Kỹ thuật

- **Xử lý Video**: Sử dụng File API của Gemini để tải lên và xử lý video
- **AI Đa phương thức (Multimodal AI)**: Kết hợp khả năng hiểu video với xử lý ngôn ngữ tự nhiên
- **Giới hạn Dung lượng Tệp**: Các tệp lớn (>100MB) có thể mất nhiều thời gian xử lý hơn
- **Định dạng được Hỗ trợ**: MP4, AVI, MOV, MKV, WEBM

## Giới hạn

- Thời gian xử lý video phụ thuộc vào dung lượng tệp và độ phức tạp
- Các tệp lớn có thể gặp lỗi khi tải lên hoặc xử lý
- Giới hạn tần suất API (rate limits) có thể áp dụng tùy theo gói Gemini API của bạn
- Một số định dạng video có thể không được hỗ trợ

## Khắc phục sự cố

- **Tải lên Thất bại**: Kiểm tra định dạng và dung lượng tệp video
- **Xử lý bị Treo**: Chờ vài phút, các tệp lớn cần nhiều thời gian
- **Lỗi API**: Xác minh API key của bạn là chính xác và còn đủ hạn mức (quota)
- **Không có Phản hồi**: Thử tải lại trang và tải video lên lại

## Được xây dựng với

- [Streamlit](https://streamlit.io/) - Framework xây dựng ứng dụng web
- [Google Gemini API](https://ai.google.dev/gemini-api) - Khả năng AI đa phương thức
- [Python](https://python.org/) - Xử lý backend

---

*Một phần của AI Engineering Hub - Xây dựng các ứng dụng AI thực tiễn*