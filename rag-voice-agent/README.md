# RAG Voice Agent thời gian thực, hỗ trợ bởi Cartesia

Dự án này triển khai một VOICE RAG Agent được hỗ trợ bởi [Cartesia](https://go.cartesia.ai/akshay)

## Cài đặt

Đảm bảo bạn đã cài đặt Python 3.11 trở lên và chạy lệnh:

```bash
pip install -r requirements.txt
```

## Triển khai 1: voice_agent_openai.py

Cách triển khai này sử dụng các dịch vụ của OpenAI cho chuyển giọng nói thành văn bản (speech-to-text) và Cartesia cho tổng hợp giọng nói (speech synthesis), giúp thiết lập đơn giản hơn nếu bạn đã có OpenAI API Key.

### Yêu cầu
1. [Cartesia AI key](https://go.cartesia.ai/akshay)
2. OpenAI API key
3. [Thông tin xác thực LiveKit](https://livekit.io/)

### Thiết lập
1. Sao chép `.env.example` thành `.env`
2. Cấu hình các biến môi trường sau:
```bash
OPENAI_API_KEY=your_openai_api_key
CARTESIA_API_KEY=your_cartesia_api_key
LIVEKIT_URL=your_livekit_url
LIVEKIT_API_KEY=your_livekit_api_key
LIVEKIT_API_SECRET=your_livekit_api_secret
```

### Chạy ứng dụng
```bash
python voice_agent_openai.py start
```

### Kết nối tới Agent Playground

[Livekit Agents Playground](https://agents-playground.livekit.io/)

## Triển khai 2: voice_agent.py

Cách triển khai này sử dụng AssemblyAI để xử lý giọng nói và Ollama (với Gemma) cho các tác vụ ngôn ngữ.

### Thiết lập

1. **Cài đặt Ollama**
   ```bash
   # For macOS
   brew install ollama
   
   # For Linux
   curl -fsSL https://ollama.com/install.sh | sh
   ```

2. **Kéo mô hình Gemma**
   ```bash
   ollama pull gemma3
   ```

3. **Cấu hình môi trường**
   Sao chép `.env.example` thành `.env` và thiết lập:
   ```bash
   CARTESIA_API_KEY=your_cartesia_api_key
   ASSEMBLYAI_API_KEY=your_assemblyai_api_key
   LIVEKIT_URL=your_livekit_url
   LIVEKIT_API_KEY=your_livekit_api_key
   LIVEKIT_API_SECRET=your_livekit_api_secret
   ```

### Chạy ứng dụng
1. Khởi động Ollama server:
   ```bash
   ollama serve
   ```

2. Trong một cửa sổ terminal mới, chạy voice agent:
   ```bash
   python voice_agent.py start
   ```

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork repository và gửi pull request với các cải tiến của bạn.
