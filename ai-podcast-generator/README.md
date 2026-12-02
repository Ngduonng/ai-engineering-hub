# Trình tạo Podcast AI (AI Podcast Generator)
Chuyển đổi bất kỳ bài viết web hoặc bài blog nào thành một tập podcast hấp dẫn giữa hai người nói bằng các khả năng tiên tiến của [Minimax](https://www.minimax.io/) M2.1 và [Minimax](https://www.minimax.io/) Speech 2.6.

## Tổng quan

AI Podcast Generator là một công cụ thông minh giúp chuyển đổi nội dung văn bản thành các đoạn hội thoại podcast tự nhiên. Chỉ cần cung cấp một URL, hệ thống sẽ:

- Thu thập và trích xuất nội dung sạch từ bất kỳ trang web nào
- Tạo kịch bản podcast hấp dẫn cho hai người dẫn (host) với mạch trò chuyện tự nhiên
- Chuyển đổi kịch bản văn bản thành các phân đoạn âm thanh cho podcast
- Ghép tất cả các phân đoạn lại thành một tập podcast hoàn chỉnh, sẵn sàng để nghe

### Bộ công nghệ

- **Minimax-M2.1** để tạo kịch bản thông minh và chuyển đổi hội thoại
- **Minimax Speech 2.6** để chuyển văn bản thành giọng nói tự nhiên với nhiều tùy chọn giọng đọc
- **Firecrawl** để thu thập dữ liệu web và trích xuất nội dung mạnh mẽ
- **Streamlit** để tạo giao diện web trực quan và tương tác

## Cách hoạt động

1. **Trích xuất nội dung**: Firecrawl thu thập dữ liệu từ URL được cung cấp và trích xuất nội dung sạch, có cấu trúc
2. **Tạo kịch bản**: Minimax-M2.1 phân tích nội dung và tạo ra đoạn hội thoại podcast hấp dẫn giữa hai người dẫn
4. **Tổng hợp âm thanh**: Mỗi phân đoạn hội thoại được chuyển thành giọng nói bằng các mô hình TTS tiên tiến của Minimax
5. **Ghép nối**: Tất cả các phân đoạn âm thanh được kết hợp liền mạch thành một tệp podcast duy nhất
6. **Phân phối**: Người dùng có thể nghe, tải xuống và chia sẻ podcast do AI tạo ra của mình

## Cài đặt & Thiết lập

**Yêu cầu tiên quyết**: Python 3.12+
    
1. **Cài đặt các thư viện phụ thuộc:**
    Trước tiên, cài đặt `uv` và thiết lập môi trường:
    ```bash
    # MacOS/Linux
    curl -LsSf https://astral.sh/uv/install.sh | sh

    # Windows
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```

    Cài đặt các thư viện phụ thuộc:
    ```bash
    # Create a new directory for our project
    uv init ai-podcast-generator
    cd ai-podcast-generator

    # Create virtual environment and activate it
    uv venv
    source .venv/bin/activate  # MacOS/Linux

    .venv\Scripts\activate     # Windows

    # Install dependencies
    uv sync
    ```

2. **Thiết lập các biến môi trường:**
   Tạo một tệp `.env` với các API key của bạn như được chỉ định trong tệp `.env.example`:
   ```env
   MINIMAX_API_KEY=<YOUR_MINIMAX_API_KEY>
   FIRECRAWL_API_KEY=<YOUR_FIRECRAWL_API_KEY>
   OPENROUTER_API_KEY=<YOUR_OPENROUTER_API_KEY>
   ```

3. **Lấy API key của bạn:**

   - **Minimax**: [platform.minimax.io](https://platform.minimax.io)
   - **Firecrawl**: [firecrawl.dev](https://firecrawl.dev)
   - **OpenRouter**: [openrouter.ai](https://openrouter.ai)

   Bạn có thể nhập trực tiếp các key này vào thanh bên (sidebar) của ứng dụng khi chạy.

## Cách sử dụng

### Chạy ứng dụng Web

```bash
streamlit run app.py
```

Ứng dụng sẽ mở tại `http://localhost:8501`

### Sử dụng ứng dụng

1. **Nhập API Key**: Nhập các API key của Firecrawl, OpenRouter và Minimax ở thanh bên trái
2. **Cung cấp URL**: Nhập URL của bài viết hoặc bài blog bạn muốn chuyển đổi
3. **Tạo Podcast**: Nhấp vào "Generate Podcast" và xem điều kỳ diệu diễn ra
4. **Nghe & Tải xuống**: Sau khi hoàn tất, hãy nghe podcast của bạn hoặc tải xuống để nghe sau


## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận ngay một cuốn eBook Khoa học Dữ liệu MIỄN PHÍ** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các hướng dẫn, phân tích chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn.