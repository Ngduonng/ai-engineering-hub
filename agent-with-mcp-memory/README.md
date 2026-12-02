# Khóa học cấp tốc: Xây dựng AI Agent với các công cụ mã nguồn mở

Dự án này là một khóa học cấp tốc thực hành về việc xây dựng AI Agent bằng bộ công nghệ 100% mã nguồn mở! Bạn sẽ học được:

- AI Agent là gì
- Kết nối các agent với công cụ
- Tổng quan về MCP (Multi-Component Protocol)
- Thay thế các công cụ thông thường bằng máy chủ MCP
- Thiết lập khả năng quan sát (observability) và theo dõi (tracing)

Tất cả các khái niệm đều được minh họa bằng mã nguồn thực tế, có thể chạy trực tiếp.

### Xem hướng dẫn này trên YouTube
<a href="https://youtu.be/R6sMAZaTCR4">
  <img src="assets/thumbnail.jpeg" alt="Watch this tutorial on YouTube" width="550"/>
</a>

## AI Agent là gì?

Một AI Agent sử dụng LLM làm bộ não, có bộ nhớ để lưu giữ ngữ cảnh và có thể thực hiện các hành động trong thế giới thực thông qua các công cụ (như duyệt web, chạy mã, v.v.).

Nói ngắn gọn: nó suy nghĩ, ghi nhớ và hành động.

## Bộ công nghệ sử dụng

- [CrewAI](https://github.com/crewAIInc) — Xây dựng các agent sẵn sàng cho MCP
- [Zep Graphiti](https://github.com/getzep/graphiti) — Bổ sung bộ nhớ giống con người
- [CometML Opik](https://github.com/comet-ml/opik) — Quan sát và theo dõi hệ thống
- 100% mã nguồn mở!

## Tổng quan hệ thống

Dưới đây là cách hệ thống hoạt động:

1. Người dùng gửi một truy vấn
2. Trợ lý chạy tìm kiếm web thông qua MCP
3. Truy vấn + kết quả được gửi đến Trình quản lý Bộ nhớ (Memory Manager)
4. Memory Manager lưu trữ ngữ cảnh trong Graphiti
5. Agent phản hồi tạo ra câu trả lời cuối cùng

---

### Thiết lập

- **Thiết lập Ollama:**

1. Cài đặt Ollama bằng cách làm theo hướng dẫn chính thức cho hệ điều hành của bạn:

   **Đối với macOS:**
   ```bash
   curl -fsSL https://ollama.com/install.sh | sh
   ```

   **Đối với Linux:**
   ```bash
   curl -fsSL https://ollama.com/install.sh | sh
   ```

   **Đối với Windows:**
   Tải xuống và cài đặt từ [trang web chính thức của Ollama](https://ollama.com/download)

2. Tải về mô hình cần thiết:
   ```bash
   ollama pull llama3.2
   ```

Bạn sẽ thấy phản hồi từ mô hình. Nếu gặp bất kỳ lỗi nào, hãy kiểm tra xem Ollama có đang chạy hay không bằng lệnh:


- **Thêm tất cả các key cần thiết:**
  
  Tạo một tệp `.env` mới ở thư mục gốc của dự án, sử dụng `.env.example` làm mẫu. Sao chép tệp mẫu và điền các API key cùng thông tin bí mật của riêng bạn khi cần.
  
  ```bash
  cp .env.example .env
  # Then edit .env to add your keys
  ```

- **Cài đặt các thư viện phụ thuộc:**
  
  Chạy lệnh sau tại thư mục gốc của dự án để cài đặt tất cả các thư viện phụ thuộc bắt buộc:
  
  ```bash
  uv sync
  ```

#### Khởi động các máy chủ MCP:

- **Khởi động máy chủ Linkup:**

  [Lấy Linkup API key của bạn tại đây](https://www.linkup.so/)
  
  Chạy lệnh sau tại thư mục gốc của dự án:
  
  ```bash
  python server.py
  ```

- **Khởi động máy chủ Graphiti MCP:**
  
  Phần này chỉ dành cho nhu cầu sử dụng nâng cao, bạn vẫn có thể học toàn bộ kiến thức nền tảng chỉ với máy chủ Linkup MCP.

  Làm theo hướng dẫn trong [Graphiti MCP README](https://github.com/patchy631/ai-engineering-hub/blob/main/graphiti-mcp/README.md)


## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận ngay một cuốn eBook Khoa học Dữ liệu MIỄN PHÍ** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các hướng dẫn, phân tích chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Hãy thoải mái fork kho lưu trữ này và gửi pull request kèm theo các cải tiến của bạn.
