# [Bot Giọng nói Thời gian thực](https://blog.dailydoseofds.com/p/assemblyai-voicebot)

Ứng dụng này cung cấp một hướng dẫn viên du lịch đàm thoại thời gian thực dành cho du khách đến thăm London, Vương quốc Anh. Được hỗ trợ bởi AssemblyAI, ElevenLabs và OpenAI, ứng dụng chuyển đổi giọng nói của bạn thành văn bản, tạo phản hồi bằng AI và phát lại dưới dạng âm thanh. Nó đóng vai trò như một trợ lý thân thiện giúp lên kế hoạch cho chuyến đi của bạn, đưa ra những hướng dẫn ngắn gọn và tự nhiên như đang trò chuyện.

## Video Demo

Nhấp vào liên kết bên dưới để xem video demo Trợ lý AI hoạt động thực tế:

[Xem video](Voicebot%20video.MP4)

## Tính năng
- Chuyển đổi giọng nói thành văn bản (speech-to-text) theo thời gian thực bằng AssemblyAI.
- Tạo phản hồi bằng AI sử dụng GPT-3.5-Turbo của OpenAI.
- Tổng hợp và phát lại giọng nói với ElevenLabs.

## Thiết lập API Key
Trước khi chạy ứng dụng, bạn cần có API Key cho các dịch vụ sau:

- [Lấy API Key cho AssemblyAI tại đây →](https://www.assemblyai.com/dashboard/signup)
- [Lấy API Key cho OpenAI tại đây →](https://platform.openai.com/api-keys)
- [Lấy API Key cho ElevenLabs tại đây →](https://elevenlabs.io/app/sign-in)

Cập nhật các API Key trong mã nguồn bằng cách thay thế các giá trị giữ chỗ (placeholder) trong lớp `AI_Assistant`.

## Chạy ứng dụng

```bash
python app.py
```
---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp
Mọi đóng góp đều được hoan nghênh! Vui lòng fork repository và gửi pull request với các cải tiến của bạn.
