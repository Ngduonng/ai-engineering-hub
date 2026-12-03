
# Local ChatGPT (Vision)

Dự án này tận dụng mô hình đa phương thức **`qwen2.5vl:7b`** (thay cho `llama3.2-vision` vốn gặp lỗi tương thích `mllama` trên các bản Ollama mới) và **Chainlit** để xây dựng ứng dụng ChatGPT đa phương thức (Text + Hình ảnh), hỗ trợ `AsyncClient`, streaming thời gian thực và **Powertool đánh giá Token**.

## Cài đặt và thiết lập

**Thiết lập Ollama**:
   ```bash
   # Cài đặt ollama trên linux
   curl -fsSL https://ollama.com/install.sh | sh
   # Tải model Vision tương thích Ollama mới (hoặc qwen2.5vl:3b nếu muốn nhẹ hơn)
   ollama pull qwen2.5vl:7b
   ```


**Cài đặt các gói phụ thuộc**:
   Đảm bảo bạn đã cài đặt Python 3.11 trở lên.
   ```bash
   pip install pydantic==2.10.1 chainlit ollama
   ```

**Chạy ứng dụng**:

   Nếu chạy Ollama trên Google Colab (qua Pinggy/ngrok), đặt biến môi trường `OLLAMA_HOST` trước khi chạy (có thể đổi model qua `OLLAMA_MODEL`, mặc định `qwen2.5vl:7b`):
   ```bash
   export OLLAMA_HOST="https://<link-ollama-cua-ban>"
   ```

   Chạy ứng dụng Chainlit như sau:
   ```bash
   chainlit run app.py -w --host 0.0.0.0 --port 8000
   ```

## Tính năng Powertool đo Token Vision
* Hiển thị ngay dưới mỗi câu trả lời số lượng ảnh gửi vào, tổng Input/Output tokens (giúp quan sát 1 tấm ảnh tốn thêm bao nhiêu Input tokens), tốc độ sinh (`tokens/s`) và độ trễ xử lý.
* Gõ `/stats` để xem bảng tổng hợp cả phiên, `/reset` để làm mới hội thoại, hoặc `/help` để xem trợ giúp.

## Video Demo

Nhấn vào liên kết bên dưới để xem video demo hoạt động của AI Assistant:

[Xem video](video-demo.mp4)

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Data Science khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork repository và gửi pull request với những cải tiến của bạn.
