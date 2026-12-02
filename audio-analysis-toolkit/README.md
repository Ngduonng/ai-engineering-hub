# Bộ công cụ Phân tích Âm thanh AssemblyAI

Dự án này minh họa cách xây dựng một hệ thống phân tích âm thanh được vận hành bởi AssemblyAI và Model Context Protocol (MCP).

Chúng tôi sử dụng bộ công nghệ sau:

- AssemblyAI để chuyển giọng nói thành văn bản và phân tích âm thanh (audio-RAG)
- Streamlit cho giao diện web tương tác
- Cursor làm MCP host để truy cập theo chương trình (programmatic access)

## Thiết lập và Cài đặt

Đảm bảo hệ thống của bạn đã cài đặt Python 3.12 trở lên.

### Cài đặt các thư viện phụ thuộc

```bash
# Clone the repository and navigate to the project directory
# git clone <your-repo-url>
cd project-name

# Create a virtual environment
python -m venv .venv

# Activate the virtual environment
# MacOS/Linux
source .venv/bin/activate
# Windows
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Cấu hình các biến môi trường
Sao chép `.env.example` thành `.env` và cấu hình các biến môi trường sau:

```
ASSEMBLYAI_API_KEY=your_assemblyai_api_key
```

## Cách sử dụng

### 1. Chạy dưới dạng Ứng dụng Streamlit (Giao diện Tương tác)

Khởi chạy ứng dụng web để phân tích âm thanh tương tác:

```bash
streamlit run app.py
```

- **Tải lên Âm thanh**: Kéo và thả hoặc duyệt chọn các tệp âm thanh (WAV, MP3, MP4, M4A, FLAC)
- **Xử lý**: Ứng dụng tự động xử lý âm thanh của bạn bằng AssemblyAI
- **Phân tích**: Điều hướng qua các tab khác nhau để khám phá kết quả:
  - Xem bản ghi chép (transcription) kèm dấu thời gian
  - Đọc bản tóm tắt do AI tạo ra
  - Phân tích mẫu hình người nói (speaker patterns)
  - Khám phá phân tích cảm xúc (sentiment analysis)
  - Khám phá các chủ đề chính
  - Trò chuyện với nội dung âm thanh của bạn

### 2. Chạy dưới dạng Máy chủ MCP (cho tích hợp Cursor/Agent)

Trước tiên, thiết lập máy chủ MCP của bạn như sau:

1. Đi tới phần cài đặt (settings) của Cursor
2. Chọn MCP Tools
3. Thêm một máy chủ MCP toàn cục mới (global MCP server).
4. Trong tệp JSON, thêm nội dung sau:

```json
{
    "mcpServers": {
        "assemblyai": {
            "command": "python",
            "args": [
                "server.py"
            ],
            "env": {
                "ASSEMBLYAI_API_KEY": "YOUR_ASSEMBLYAI_API_KEY"
            }
        }
    }
}
```
Bây giờ bạn sẽ thấy máy chủ MCP được liệt kê trong phần cài đặt MCP. Trong cài đặt MCP của Cursor, hãy đảm bảo bật nút chuyển đổi (toggle) để kết nối máy chủ với host.

Hoàn tất! Máy chủ của bạn hiện đã sẵn sàng và đang chạy.

## Các công cụ MCP

Máy chủ MCP tùy chỉnh cung cấp các công cụ sau:

- **transcribe_audio**: Nạp và chuyển đổi âm thanh thành văn bản, trả về các câu kèm dấu thời gian
- **get_audio_data**: Truy xuất các đặc trưng từ bản ghi gần nhất, bao gồm:
  - Toàn bộ văn bản bản ghi (transcript)
  - Các câu kèm dấu thời gian
  - Bản tóm tắt
  - Nhãn người nói (speaker labels)
  - Phân tích cảm xúc
  - Danh mục chủ đề

Bây giờ bạn có thể nạp các tệp âm thanh của mình, truy xuất dữ liệu liên quan và truy vấn tất cả bằng Cursor Agent hoặc bất kỳ MCP client tương thích nào. Agent có thể phân tích, tóm tắt và trả lời các câu hỏi về âm thanh của bạn chỉ với một truy vấn duy nhất.

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận ngay một cuốn eBook Khoa học Dữ liệu MIỄN PHÍ** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các hướng dẫn, phân tích chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Hãy thoải mái fork kho lưu trữ này và gửi pull request kèm theo các cải tiến của bạn.


