
# Local ChatGPT

Dự án này tận dụng DeepSeek-R1 và Chainlit để xây dựng một ứng dụng mini-ChatGPT chạy hoàn toàn cục bộ 100%, hỗ trợ `AsyncClient` không chặn giao diện, streaming token theo thời gian thực, tách riêng quá trình suy luận (`thinking` / `<think>...</think>`) vào `cl.Step`, và tích hợp **Powertool đánh giá Token & hiệu năng** cho từng câu hỏi.

## Tính năng Powertool đo Token
* **Tự động đo sau mỗi lượt hỏi:** Hiển thị thanh thu gọn ngay dưới câu trả lời gồm tổng token, số token đầu vào (`prompt_eval_count`), số token đầu ra (`eval_count`), tốc độ sinh (`tokens/s`), thời gian nạp model/đọc prompt/sinh câu trả lời và ước tính tỷ lệ suy luận vs trả lời.
* **Lệnh tương tác trực tiếp trong khung chat:**
  * `/stats`: Xem bảng tổng hợp Token & tốc độ của tất cả các lượt từ đầu phiên (giúp quan sát Input tokens tăng dần khi lịch sử hội thoại dài lên).
  * `/reset`: Xóa lịch sử hội thoại và đặt lại bộ đếm token về `0`.
  * `/help`: Xem danh sách lệnh Powertool.

## Cài đặt và thiết lập

**Thiết lập Ollama**:
   ```bash
   # setup ollama on linux 
   curl -fsSL https://ollama.com/install.sh | sh
   # pull the DeepSeek-R1 model
   ollama pull deepseek-r1 
   ```


**Cài đặt các gói phụ thuộc**:
   Đảm bảo bạn đã cài đặt Python 3.11 trở lên.
   ```bash
   pip install pydantic==2.10.1 chainlit ollama
   ```

**Chạy ứng dụng**:

   Nếu chạy Ollama ở máy khác (ví dụ trên Google Colab qua Pinggy/ngrok), đặt biến môi trường `OLLAMA_HOST` trước khi chạy (tùy chọn đổi model qua `OLLAMA_MODEL`):
   ```bash
   export OLLAMA_HOST="https://<link-ollama-cua-ban>"
   ```

   Chạy ứng dụng Chainlit như sau:
   ```bash
   chainlit run app.py -w --host 0.0.0.0 --port 8000
   ```

## Video Demo

Nhấn vào liên kết bên dưới để xem video demo hoạt động của AI Assistant:

[Xem video](deepseek-chatgpt.mp4)

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Data Science khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork repository và gửi pull request với những cải tiến của bạn.
