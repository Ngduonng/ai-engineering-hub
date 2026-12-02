# ChatGPT cục bộ với giao diện hiển thị quá trình suy luận (Thinking UI)

Dự án này tận dụng Qwen3:4B và Streamlit để tạo ra một ứng dụng mini-ChatGPT chạy hoàn toàn cục bộ 100%.

## Cài đặt và thiết lập

**Thiết lập Ollama**:
   ```bash
   # setup ollama on linux 
   curl -fsSL https://ollama.com/install.sh | sh
   # pull the Qwen3:4B model
   ollama pull qwen3:4b 
   ```


**Cài đặt các thư viện phụ thuộc**:
   Đảm bảo bạn đã cài đặt Python 3.11 trở lên.
   ```bash
   pip install streamlit ollama
   ```

**Chạy ứng dụng**:

   Chạy ứng dụng Streamlit như sau:
   ```bash
   streamlit run app.py -w
   ```

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork repository và gửi pull request với các cải tiến của bạn.
