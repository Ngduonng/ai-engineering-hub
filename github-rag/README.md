# Ứng dụng RAG 100% cục bộ để trò chuyện với GitHub!

Dự án này tận dụng GitIngest để phân tích một kho lưu trữ GitHub sang định dạng markdown và sử dụng LlamaIndex để điều phối RAG trên dữ liệu đó.


## Cài đặt và Thiết lập

**Cài đặt các thư viện phụ thuộc**:
   Đảm bảo bạn đã cài đặt Python 3.9 trở lên (đã kiểm thử với Python 3.11.9).
   
   **Tùy chọn 1: Sử dụng requirements.txt (Khuyên dùng)**
   ```bash
   pip install -r requirements.txt
   ```
   
   **Tùy chọn 2: Cài đặt thủ công**
   ```bash
   pip install gitingest llama-index llama-index-llms-ollama llama-index-llms-openai llama-index-agent-openai llama-index-embeddings-huggingface streamlit pandas python-dotenv huggingface-hub
   ```

**Thiết lập môi trường**:
   Để tích hợp OpenAI, hãy tạo tệp `.env` trong thư mục dự án:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

**Chạy ứng dụng**:

Đảm bảo bạn đang chạy Ollama Server, sau đó bạn có thể chạy lệnh sau để khởi động ứng dụng Streamlit: ```streamlit run app_local.py```.

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ Sách điện tử Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật những hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn.
