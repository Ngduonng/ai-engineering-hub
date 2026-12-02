# Voice Agent tích hợp MCP

Dự án này triển khai một voice agent kết hợp khả năng tìm kiếm web thông qua Firecrawl với các thao tác cơ sở dữ liệu Supabase thông qua MCP (Model Context Protocol).

## Cài đặt

Đảm bảo bạn đã cài đặt Python 3.x và chạy lệnh:

```bash
pip install -r requirements.txt
```

## Triển khai: agent.py

Bản triển khai này sử dụng dịch vụ của AssemblyAI cho chuyển đổi giọng nói thành văn bản (speech-to-text), cùng với Firecrawl cho tìm kiếm web và Supabase cho các thao tác cơ sở dữ liệu.

### Yêu cầu

- Firecrawl API key
- Supabase access token
- OpenAI API key
- AssemblyAI API key
- Thông tin xác thực LiveKit

### Thiết lập

Sao chép `.env.example` sang `.env` và cấu hình các biến môi trường sau:

```
FIRECRAWL_API_KEY=your_firecrawl_api_key
SUPABASE_ACCESS_TOKEN=your_supabase_token
OPENAI_API_KEY=your_openai_api_key
ASSEMBLYAI_API_KEY=your_assemblyai_api_key
LIVEKIT_URL=your_livekit_url
LIVEKIT_API_KEY=your_livekit_api_key
LIVEKIT_API_SECRET=your_livekit_api_secret
```

### Chạy ứng dụng

Khởi động agent bằng lệnh:

```bash
python agent.py
```

Agent sẽ thực hiện:
1. Kết nối tới LiveKit
2. Khởi tạo MCP server để tích hợp Supabase
3. Thiết lập các tính năng tương tác bằng giọng nói
4. Bắt đầu lắng nghe đầu vào từ người dùng

## Tính năng

- Tìm kiếm web theo thời gian thực sử dụng Firecrawl
- Tích hợp cơ sở dữ liệu Supabase thông qua MCP
- Khả năng tương tác bằng giọng nói:
  - Silero VAD (Voice Activity Detection)
  - AssemblyAI Speech-to-Text
  - OpenAI GPT-4 để xử lý ngôn ngữ
  - OpenAI TTS cho chuyển đổi văn bản thành giọng nói (text-to-speech)

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Data Science khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Hãy thoải mái fork repository này và gửi pull request với những cải tiến của bạn.
