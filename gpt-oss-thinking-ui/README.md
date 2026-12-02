# Chạy GPT-OSS cục bộ với Thinking UI 🧠

Trải nghiệm sức mạnh suy luận của GPT-OSS ngay trên máy cục bộ - xem chính xác cách mô hình tư duy qua từng vấn đề trước khi đưa ra câu trả lời cho bạn.

## Tại sao điều này quan trọng

- 🏠 **100% Cục bộ (Local)**: Chạy GPT-OSS trên phần cứng của riêng bạn bằng Ollama
- 🧠 **Theo dõi quá trình tư duy**: Quan sát quá trình suy luận của mô hình hiển thị trong các bảng điều khiển có thể mở rộng
- 🔒 **Ưu tiên quyền riêng tư**: Các cuộc trò chuyện của bạn không bao giờ rời khỏi máy tính của bạn
- ⚡ **GPT-OSS:20B**: Khả năng suy luận nâng cao với hỗ trợ tư duy gốc (native thinking)
- 💰 **Chi phí bằng 0**: Không phí API hay giới hạn mức sử dụng

## Tính năng chính

- **Thinking UI**: Các bảng có thể mở rộng hiển thị quá trình suy luận của mô hình
- **Streaming thời gian thực**: Xem phản hồi được tạo ra ngay khi mô hình đang suy nghĩ
- **Lịch sử trò chuyện**: Lưu giữ toàn bộ lịch sử trò chuyện cùng với quá trình tư duy
- **Giao diện gọn gàng**: Giao diện người dùng chuyên nghiệp với logo OpenAI và Ollama

## Cài đặt và Thiết lập

### Yêu cầu tiên quyết
- Python 3.12 trở lên
- [uv](https://docs.astral.sh/uv/) (khuyên dùng) hoặc pip

### 1. Thiết lập Ollama

```bash
# Install Ollama (Linux/macOS)
curl -fsSL https://ollama.com/install.sh | sh

# Pull the GPT-OSS model
ollama pull gpt-oss:20b
```

### 2. Cài đặt các thư viện phụ thuộc

**Sử dụng uv (khuyên dùng):**
```bash
uv sync
```

**Sử dụng pip:**
```bash
pip install streamlit ollama
```

### 3. Chạy ứng dụng

```bash
uv run streamlit run app.py
# or with pip: streamlit run app.py
```

Ứng dụng sẽ khả dụng tại `http://localhost:8501` (hoặc 8502 nếu cổng 8501 đang bận).

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ Sách điện tử Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật những hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn.
