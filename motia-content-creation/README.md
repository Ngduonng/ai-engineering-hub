# Workflow Tự động hóa Mạng xã hội sử dụng Motia

Một agent tạo nội dung tinh gọn được xây dựng với [Motia](https://github.com/MotiaDev/motia), giúp chuyển đổi các bài viết thành các chuỗi bài đăng Twitter (Twitter threads) và bài viết LinkedIn hấp dẫn bằng AI.

Chúng tôi sử dụng ngăn xếp công nghệ sau:
- Motia làm framework backend hợp nhất
- Firecrawl để thu thập (scrape) nội dung web
- Ollama để phục vụ mô hình Deepseek-R1 cục bộ

## 🎯 Tổng quan

**Workflow**

Workflow của chúng tôi gồm 4 bước chính:

```
API → Scrape → Generate → Schedule
```

1. **API**: Nhận URL bài viết qua yêu cầu POST
2. **Scrape**: Trích xuất nội dung bằng Firecrawl ở định dạng markdown
3. **Generate**: Tạo nội dung Twitter & LinkedIn bằng Deepseek-R1
4. **Schedule**: Lưu nội dung dưới dạng bản nháp trong Typefully để xem lại

## 🛠️ Thiết lập

### Yêu cầu tiên quyết

- Node.js 18+
- Python 3.x
- API Key cho:
  - Firecrawl
  - Typefully

### Cài đặt

1. **Cài đặt Ollama:**
   ```bash
   # Setting up Ollama on linux
   curl -fsSL https://ollama.com/install.sh | sh

   # Pull the Deepseek-R1 model
   ollama pull deepseek-r1
   ```

2. **Cài đặt các thư viện phụ thuộc của dự án:**
   ```bash
   npm install or pnpm install
   ```

3. **Cấu hình môi trường:**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```
   hoặc tạo tệp `.env` trong thư mục gốc với các biến sau:
   ```bash
    FIRECRAWL_API_KEY=your_firecrawl_api_key
    TYPEFULLY_API_KEY=your_typefully_api_key
   ```

4. **Khởi động máy chủ phát triển:**
   ```bash
   npm run dev
   ```

## 🚀 Cách sử dụng

### Tạo nội dung

Gửi một yêu cầu POST để kích hoạt quá trình tạo nội dung:

```bash
curl -X POST http://localhost:3000/generate-content \\
  -H "Content-Type: application/json" \\
  -d '{"url": "https://example.com/article"}'
```

**Phản hồi:**
```json
{
  "message": "Content generation started",
  "requestId": "req_123456",
  "url": "https://example.com/article",
  "status": "processing"
}
```

### Xem kết quả

Sau khi quá trình xử lý hoàn tất:
1. Truy cập [Typefully](https://typefully.com/drafts)
2. Xem lại chuỗi bài đăng Twitter và bài viết LinkedIn đã tạo
3. Chỉnh sửa nếu cần và đăng bài!

## 📁 Cấu trúc dự án

```
social-media-automation/
├── steps/
│   ├── api.step.py                   # API endpoint handler
│   ├── scrape.step.py                # Firecrawl integration
│   ├── generate-linkedin.step.py     # Ollama Linkedin generation
│   ├── generate-twitter.step.py      # Ollama Twitter generation
│   ├── schedule-twitter.step.ts      # Twitter Typefully scheduling
│   └── schedule-linkedin.step.ts     # LinkedIn Typefully scheduling
├── prompts/
│   ├── twitter-prompt.txt   # Twitter generation prompt
│   └── linkedin-prompt.txt  # LinkedIn generation prompt
├── config/
│   └── index.js             # Configuration management
├── package.json
├── motia-workbench.json
├── requirements.txt
└── README.md
```

## 🔍 Giám sát

Motia workbench cung cấp một giao diện tương tác nơi bạn có thể dễ dàng gỡ lỗi và giám sát các luồng xử lý của mình dưới dạng sơ đồ tương tác. Công cụ này tự động chạy cùng với máy chủ phát triển.

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận miễn phí một cuốn eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request với các cải tiến của bạn.
