# Trợ lý Bộ nhớ Zep (Zep Memory Assistant)

Chúng ta đang xây dựng một AI Agent với khả năng ghi nhớ giống con người, tích hợp backend bộ nhớ dài hạn của [Zep](https://www.getzep.com/) với framework AutoGen của Microsoft, cho phép các agent lưu giữ, gợi nhớ và quản lý bộ nhớ theo ngữ cảnh xuyên suốt các cuộc hội thoại — mở đường cho những tương tác đa tác tử thông minh hơn, cá nhân hóa hơn và bền vững hơn.

Chúng tôi sử dụng:

- [Zep](https://www.getzep.com/) cho lớp bộ nhớ (memory layer) của AI Agent
- Autogen (Điều phối Agent)
- Ollama làm Nhà cung cấp Mô hình (Model Provider)
- Qwen 3 (LLM)
- Streamlit để đóng gói logic vào một giao diện người dùng tương tác

## Cài đặt

Chạy các lệnh sau tại thư mục gốc của dự án

### Thiết lập Ollama

```bash
# Setting up Ollama on linux
curl -fsSL https://ollama.com/install.sh | sh

# Pull the Qwen 3 4B model
ollama pull qwen3:4b
```

### Cài đặt các thư viện phụ thuộc

```bash
uv sync
```

### Chạy Ứng dụng

Chạy ứng dụng bằng lệnh:

```bash
streamlit run app.py
```

[Lấy Zep API key của bạn tại đây](https://www.getzep.com/)

## 📬 Cập nhật thông tin mới nhất qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, góc nhìn chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Hãy thoải mái fork kho lưu trữ này và gửi pull request kèm theo các cải tiến của bạn.