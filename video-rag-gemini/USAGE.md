# 🎬 Hướng dẫn sử dụng Video RAG

Hướng dẫn này sẽ giúp bạn bắt đầu với bản demo Video RAG sử dụng Gemini API của Google.

## Bắt đầu nhanh

### 1. Thiết lập Môi trường

```bash
# Clone or navigate to the video-rag-gemini directory
cd video-rag-gemini

# Install dependencies
pip install -r requirements.txt

# Test your setup
python test_setup.py
```

### 2. Lấy Gemini API Key

1. Truy cập [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Đăng nhập bằng tài khoản Google của bạn
3. Nhấp vào "Create API Key"
4. Sao chép API key của bạn

### 3. Cấu hình API Key

**Tùy chọn A: Biến môi trường (Khuyên dùng)**
```bash
# Create .env file
cp .env.example .env

# Edit .env file and add your API key
GEMINI_API_KEY=your_actual_api_key_here
```

**Tùy chọn B: Nhập trong Ứng dụng**
- Bạn cũng có thể nhập trực tiếp API key vào thanh bên của Streamlit

### 4. Chạy Ứng dụng

```bash
streamlit run app.py
```

Ứng dụng sẽ mở trong trình duyệt của bạn tại `http://localhost:8501`

## Sử dụng Ứng dụng

### Bước 1: Nhập API Key
- Nếu bạn chưa thiết lập biến môi trường, hãy nhập Gemini API key vào thanh bên
- Key sẽ được che ký tự để đảm bảo bảo mật

### Bước 2: Tải Video lên
- Nhấp vào "Choose a video file" ở thanh bên
- Các định dạng được hỗ trợ: MP4, AVI, MOV, MKV, WEBM
- Giới hạn dung lượng tệp: ~100MB (các tệp lớn hơn có thể bị lỗi)
- Chờ video được xử lý (quá trình này có thể mất vài phút)

### Bước 3: Bắt đầu Trò chuyện
- Khi quá trình xử lý hoàn tất, bạn sẽ thấy các câu hỏi mẫu
- Nhấp vào các câu hỏi mẫu hoặc tự nhập câu hỏi của bạn
- Hỏi bất cứ điều gì về nội dung video!

## Câu hỏi mẫu

### Phân tích chung
- "What is happening in this video?"
- "Summarize the main events"
- "Describe the overall scene"

### Con người & Đối tượng
- "Who are the people in this video?"
- "What objects can you see?"
- "Describe the clothing or appearance of people"

### Hành động & Sự kiện
- "What actions are taking place?"
- "What is the sequence of events?"
- "What happens at the beginning/middle/end?"

### Môi trường & Bối cảnh
- "What is the setting or location?"
- "Describe the environment"
- "What time of day is it?"

### Chi tiết cụ thể
- "What colors are prominent in the video?"
- "What sounds might be present?" (Lưu ý: Gemini phân tích nội dung hình ảnh)
- "What emotions are expressed?"

## Mẹo để có Kết quả tốt nhất

### Chất lượng Video
- Sử dụng video rõ nét, đủ ánh sáng
- Tránh cảnh quay quá rung hoặc mờ
- Độ phân giải cao hơn thường cho kết quả tốt hơn

### Loại câu hỏi
- Đặt câu hỏi cụ thể
- Hỏi về các yếu tố hình ảnh (Gemini không thể nghe âm thanh)
- Chia nhỏ các câu hỏi phức tạp thành nhiều phần đơn giản hơn

### Quản lý Tệp
- Giữ tệp video dưới 100MB khi có thể
- Sử dụng các định dạng phổ biến (MP4 là ổn định nhất)
- Nén các tệp lớn nếu cần thiết

## Khắc phục sự cố

### Các lỗi thường gặp

**"Error uploading video"**
- Kiểm tra định dạng và dung lượng tệp
- Đảm bảo kết nối internet ổn định
- Thử một tệp video khác

**"Video processing failed"**
- Tệp có thể quá lớn hoặc bị hỏng
- Thử nén video lại
- Kiểm tra xem định dạng có được hỗ trợ không

**"Error generating response"**
- API key có thể không hợp lệ hoặc đã hết hạn
- Kiểm tra hạn mức/thanh toán API của bạn
- Thử một câu hỏi đơn giản hơn trước

**Ứng dụng chậm hoặc không phản hồi**
- Video lớn mất nhiều thời gian để xử lý
- Chờ vài phút trước khi thử lại
- Tải lại trang nếu cần

### Nhận trợ giúp

1. **Kiểm tra Thiết lập**: Chạy `python test_setup.py`
2. **Xác minh API Key**: Đảm bảo key chính xác và còn hạn mức
3. **Thử nghiệm với Video nhỏ**: Thử một video ngắn, dung lượng nhỏ trước
4. **Kiểm tra Nhật ký (Logs)**: Xem terminal của Streamlit để kiểm tra thông báo lỗi

## Sử dụng nâng cao

### Demo dòng lệnh (Command Line Demo)
```bash
# Run the command-line demo
python demo.py
```

### Biến môi trường
```bash
# Set API key for session
export GEMINI_API_KEY=your_key_here

# Run app
streamlit run app.py
```

### Cấu hình Tùy chỉnh
Bạn có thể chỉnh sửa `app.py` để:
- Thay đổi mô hình Gemini (ví dụ: gemini-1.5-flash để phản hồi nhanh hơn)
- Điều chỉnh giới hạn dung lượng tệp
- Tùy chỉnh giao diện (theme UI)
- Thêm các định dạng video khác

## Giới hạn API & Chi phí

- **Gói miễn phí (Free Tier)**: Giới hạn số lượng yêu cầu mỗi phút/ngày
- **Dung lượng Tệp**: ~100MB mỗi tệp
- **Thời gian Xử lý**: Thay đổi tùy theo độ dài và độ phức tạp của video
- **Giới hạn Tần suất (Rate Limits)**: Có thể cần chờ giữa các yêu cầu

Kiểm tra [Gemini API pricing](https://ai.google.dev/pricing) để biết giới hạn và chi phí hiện tại.

## Lưu ý Bảo mật

- Không bao giờ chia sẻ công khai API key của bạn
- Sử dụng biến môi trường cho môi trường sản xuất (production)
- Ứng dụng không lưu trữ video vĩnh viễn
- Video được tải lên máy chủ của Google để xử lý

---

*Chúc bạn trò chuyện cùng video vui vẻ! 🎬✨*