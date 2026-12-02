# 🎙️ Podsite - Tạo Podcast bằng AI

Chuyển đổi nội dung web và văn bản thành các tập podcast hấp dẫn do AI tạo ra với những cuộc trò chuyện tự nhiên giữa hai người nói.

## 🚀 Hai phiên bản khả dụng

### 📱 Phiên bản thông thường (`app.py`)
- Sử dụng **OpenAI GPT-4** để tạo kịch bản
- Yêu cầu OpenAI API key
- AI trên đám mây nhanh chóng và đáng tin cậy
- Mô hình tính phí theo mức sử dụng (pay-per-use)

### 🔓 Phiên bản Mã nguồn mở (`app_oss.py`)
- Sử dụng **Ollama** với các mô hình AI cục bộ
- Không yêu cầu API key để tạo kịch bản
- Hoàn toàn riêng tư và ngoại tuyến (offline)
- Sử dụng miễn phí sau khi thiết lập

## ✨ Tính năng

- **🌐 Thu thập dữ liệu Website (Website Scraping)**: Trích xuất nội dung từ bất kỳ URL nào bằng Firecrawl
- **📋 Nhập văn bản**: Dán trực tiếp bất kỳ nội dung văn bản nào
- **🎭 Nhiều phong cách**: Chọn từ các định dạng Trò chuyện (Conversational), Phỏng vấn (Interview), Tranh luận (Debate) hoặc Giáo dục (Educational)
- **⏱️ Thời lượng linh hoạt**: Tạo podcast có thời lượng từ 5 đến 20 phút
- **🎵 Tạo âm thanh bằng AI**: Chuyển đổi kịch bản thành giọng nói tự nhiên bằng Kokoro TTS
- **📥 Tùy chọn xuất tệp**: Tải xuống cả kịch bản (JSON) và tệp âm thanh (WAV)
- **📚 Quản lý nguồn**: Lưu trữ nhiều nguồn và tạo podcast từ bất kỳ nguồn nào trong số đó

## 🚀 Bắt đầu nhanh

### Yêu cầu tiên quyết

- Python 3.11 hoặc 3.12
- Trình quản lý gói [uv](https://github.com/astral-sh/uv)

**Đối với phiên bản thông thường (`app.py`):**
- OpenAI API key (bắt buộc)
- Firecrawl API key (tùy chọn, dùng cho thu thập dữ liệu web)

**Đối với phiên bản Mã nguồn mở (`app_oss.py`):**
- Ollama đã được cài đặt và đang chạy
- Một mô hình AI cục bộ (ví dụ: `gpt-oss:20b`)

### Cài đặt

1. Điều hướng đến thư mục dự án:
```bash
cd ai-podcast-generation
```

2. Cài đặt các thư viện phụ thuộc bằng uv:
```bash
uv sync
```

3. Thiết lập các biến môi trường của bạn:
```bash
cp .env.example .env
```

4. Thêm các API key của bạn vào `.env` (cho phiên bản thông thường):
```
OPENAI_API_KEY=your_openai_api_key_here
FIRECRAWL_API_KEY=your_firecrawl_api_key_here  # Optional
```

### Chạy các ứng dụng

**Phiên bản thông thường (OpenAI):**
```bash
uv run streamlit run app.py
```

**Phiên bản Mã nguồn mở (Ollama):**
```bash
# First, ensure Ollama is running with your model
ollama serve
ollama pull gpt-oss:20b  # or your preferred model

# Then run the OSS app
uv run streamlit run app_oss.py
```

Cả hai ứng dụng sẽ mở trong trình duyệt mặc định của bạn tại `http://localhost:8501`

## 📖 Hướng dẫn sử dụng

### Bước 1: Thêm nguồn

Điều hướng đến tab "📁 Add Sources":

**Tùy chọn A: Thu thập dữ liệu Website**
1. Chọn tab "🌐 Website"
2. Nhập một URL (ví dụ: https://example.com/article)
3. Nhấp vào "Add Website"
4. Đợi nội dung được thu thập
5. Yêu cầu có `FIRECRAWL_API_KEY` trong `.env` (FIRECRAWL_API_KEY in .env)

**Tùy chọn B: Dán văn bản**
1. Chọn tab "📋 Text"
2. Nhập tên nguồn
3. Dán nội dung của bạn
4. Nhấp vào "Add Text"

Các nguồn của bạn sẽ xuất hiện ở thanh bên (sidebar) cùng với:
- Tên/tiêu đề nguồn
- Loại (Website hoặc Text)
- Số từ
- Nút xóa (🗑️) để loại bỏ

### Bước 2: Tạo Podcast

1. Điều hướng đến tab "🎙️ Studio"
2. Chọn một nguồn từ danh sách thả xuống
3. Chọn phong cách podcast của bạn:
   - **Conversational**: Thảo luận tự nhiên, thân thiện
   - **Interview**: Định dạng hỏi đáp (Q&A)
   - **Debate**: Các góc nhìn khác nhau
   - **Educational**: Mang tính giải thích kèm các câu hỏi làm rõ
4. Chọn thời lượng (5, 10, 15 hoặc 20 phút)
5. Nhấp vào "🎙️ Generate Podcast"
6. Đợi kịch bản và âm thanh được tạo
7. Tải xuống kết quả!

## 🏗️ Cấu trúc dự án

```
ai-podcast-generation/
├── app.py                          # Main Streamlit application
├── src/
│   ├── podcast/
│   │   ├── script_generator.py    # Podcast script generation
│   │   └── text_to_speech.py      # Audio generation with TTS
│   └── web_scraping/
│       └── web_scraper.py          # Web content extraction
├── outputs/                        # Generated audio files
├── pyproject.toml                  # Project dependencies (uv)
├── .env.example                    # Environment variables template
└── README.md                       # This file
```

## 🛠️ Bộ công nghệ

- **Streamlit**: Giao diện web
- **OpenAI GPT-4**: Tạo kịch bản thông qua CrewAI
- **Kokoro TTS**: Tổng hợp giọng nói từ văn bản tự nhiên
- **Firecrawl**: Trích xuất nội dung web
- **uv**: Trình quản lý gói Python tốc độ cao

## 📝 Ví dụ kết quả đầu ra

Ứng dụng tạo ra:

1. **Kịch bản Podcast** (định dạng JSON):
   - Đoạn hội thoại có cấu trúc giữa Speaker 1 và Speaker 2
   - Metadata bao gồm nguồn, thời lượng và số dòng
2. **Các tệp âm thanh** (định dạng WAV):
   - Từng phân đoạn riêng lẻ cho mỗi lượt nói của người dẫn
   - Bản podcast hoàn chỉnh đã ghép nối với các khoảng ngắt nghỉ tự nhiên
   - Âm thanh chất lượng cao 24kHz

## 🔧 Cấu hình

### Cài đặt Podcast

- **Phong cách (Style)**: Conversational, Interview, Debate, Educational
- **Thời lượng (Duration)**: 5, 10, 15 hoặc 20 phút
- Được cấu hình trong tab Studio

### Cài đặt Âm thanh

Chỉnh sửa trong `src/podcast/text_to_speech.py`:
- Giọng nói người dẫn (mặc định: `af_heart` và `am_liam`)
- Tần số lấy mẫu (mặc định: 24000 Hz)
- Thời lượng ngắt giữa các đoạn (mặc định: 0.2s)

## 🐛 Xử lý sự cố

### Thu thập dữ liệu Web không khả dụng

Nếu bạn thấy thông báo "Web scraping will not be available":
- Thêm `FIRECRAWL_API_KEY` vào tệp `.env` của bạn
- Lấy key từ https://www.firecrawl.dev
- Khởi động lại ứng dụng

### TTS không khả dụng

Nếu bạn thấy thông báo "TTS not available":
```bash
uv pip install kokoro>=0.9.4
```

### Lỗi OpenAI API

- Kiểm tra xem API key của bạn đã được thiết lập chính xác trong `.env` chưa
- Đảm bảo bạn có đủ hạn mức tín dụng API (API credits)
- Xác minh API key của bạn có quyền truy cập vào các mô hình GPT-4

### Lỗi Import

Đảm bảo tất cả các thư viện phụ thuộc đã được cài đặt:
```bash
uv sync
```

## 💡 Workflow

```
1. Add Source (URL or Text)
   ↓
2. Content is stored in session
   ↓
3. Select source in Studio
   ↓
4. Generate script (GPT-4)
   ↓
5. Generate audio (Kokoro TTS)
   ↓
6. Download script & audio
```

## 📄 Giấy phép

Dự án này là một phần của AI Engineering Hub.

## 🙏 Lời cảm ơn

- Lấy cảm hứng từ tính năng tạo podcast của NotebookLM
- Sử dụng Kokoro TTS để tổng hợp giọng nói tự nhiên
- Vận hành bởi các mô hình ngôn ngữ của OpenAI
- Thu thập dữ liệu web bởi Firecrawl

## 🤝 Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Hãy thoải mái mở issue hoặc gửi pull request.

---

Được xây dựng với ❤️ bằng Streamlit và AI
