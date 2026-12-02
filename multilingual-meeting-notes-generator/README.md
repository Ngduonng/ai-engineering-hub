# Trình tạo ghi chú cuộc họp đa ngôn ngữ

Chúng tôi đang xây dựng một trình tạo ghi chú cuộc họp đa ngôn ngữ có khả năng tự động phát hiện ngôn ngữ được nói trong cuộc họp và cung cấp bản tóm tắt toàn diện bằng tiếng Anh cùng với phân tích theo từng người nói và trích xuất các đầu việc cần làm (action items).

## Cách thức hoạt động

1. **Đầu vào âm thanh**: Người dùng tải lên tệp âm thanh cuộc họp
2. **Phát hiện ngôn ngữ**: AssemblyAI tự động phát hiện ngôn ngữ được nói (hỗ trợ 99 ngôn ngữ)
3. **Chuyển giọng nói thành văn bản (Transcription)**: Phiên âm chất lượng cao kèm phân tách người nói (speaker diarization, hỗ trợ 95 ngôn ngữ) để xác định từng người nói riêng lẻ
4. **Xử lý**: Tóm tắt và trích xuất các đầu việc cần làm bằng AI sử dụng bất kỳ LLM đa ngôn ngữ nào
5. **Kết quả**: Ghi chú cuộc họp toàn diện bao gồm bản tóm tắt tiếng Anh, phân tích người nói và các đầu việc cần làm

Chúng tôi sử dụng:

- [AssemblyAI Universal](https://www.assemblyai.com/blog/99-languages) để phát hiện ngôn ngữ và phiên âm
- Bất kỳ LLM đa ngôn ngữ nào theo lựa chọn của bạn
- [Streamlit](https://streamlit.io/) cho giao diện người dùng

## Thiết lập

Làm theo từng bước sau đây:

### Tạo tệp .env

Tạo một tệp `.env` trong thư mục gốc của dự án với nội dung sau:

```env
ASSEMBLYAI_API_KEY=<your_assemblyai_api_key>
```

### Cài đặt các thư viện phụ thuộc

```bash
uv sync
```

Lệnh này sẽ cài đặt tất cả các thư viện phụ thuộc cần thiết cho dự án bằng `uv`.

## Chạy ứng dụng

Để chạy trình tạo ghi chú cuộc họp, hãy thực thi lệnh sau:

```bash
uv run streamlit run app.py
```

Việc chạy lệnh này sẽ khởi động ứng dụng Streamlit, xử lý toàn bộ quy trình từ xử lý âm thanh đến tạo ghi chú cuộc họp.

## Cách sử dụng

1. **Tải lên âm thanh**: Tải lên tệp âm thanh (MP3, WAV, M4A, MP4)
2. **Tạo ghi chú**: Nhấp vào "Start Processing" để xử lý âm thanh
4. **Xem kết quả**: Xem lại phân tích cuộc họp toàn diện bao gồm:
   - Bản tóm tắt bằng tiếng Anh
   - Đóng góp theo từng người nói
   - Các đầu việc cần làm và nhiệm vụ
   - Bản phiên âm đầy đủ
5. **Tải xuống báo cáo**: Xuất bản tóm tắt, các đầu việc cần làm và bản phiên âm dưới dạng tệp văn bản

## Các ngôn ngữ được hỗ trợ

Ứng dụng hỗ trợ 99 ngôn ngữ bao gồm tiếng Anh, tiếng Tây Ban Nha, tiếng Pháp, tiếng Đức, tiếng Ý, tiếng Bồ Đào Nha, tiếng Nga, tiếng Nhật, tiếng Hàn, tiếng Trung, tiếng Ả Rập, tiếng Hindi và nhiều ngôn ngữ khác.

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận miễn phí một cuốn eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ này và gửi pull request với các cải tiến của bạn.
