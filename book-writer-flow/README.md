# Workflow viết sách sử dụng DeepMind Gemma 3, CrewAI và BrightData

Dự án này triển khai một hệ thống viết sách tự động sử dụng các AI Agent.
- [Bright Data](https://brdta.com/dailydoseofds) được sử dụng để thu thập dữ liệu video YouTube.
- CrewAI để xây dựng Agentic Workflow.
- Gemma 3 mới nhất của Google DeepMind làm LLM.


---
## Thiết lập và cài đặt

**Lấy BrightData API Key**:
- Truy cập [Bright Data](https://brdta.com/dailydoseofds) và đăng ký tài khoản.
- Chọn "Proxies & Scraping" và tạo một "SERP API" mới
- Chọn "Native proxy-based access"
- Bạn sẽ tìm thấy username và password của mình ở đó.
- Lưu chúng vào tệp `.env` trong thư mục `src/` (sau khi đổi tên `.env.example` thành `.env`).


```
BRIGHDATA_USERNAME="..."
BRIGHDATA_PASSWORD="..."
```

**Thiết lập Ollama**:
   ```bash
   # setup ollama on linux 
   curl -fsSL https://ollama.com/install.sh | sh
   # pull gemma3 model
   ollama pull gemma3:4b 
   ```


**Cài đặt các Dependency**:
   Đảm bảo bạn đã cài đặt Python 3.11 trở lên.
   ```bash
   pip install ollama crewai crewai-tools
   ```

---

## Chạy dự án

Cuối cùng, di chuyển vào thư mục này:
```
cd book_flow/book_writing_flow/src
```

và chạy dự án bằng lệnh sau:

```bash
python book_writing_flow/main.py
```

## Kết quả mẫu

Cuốn sách được tạo bởi Workflow về chủ đề "Astronomy in 2025" được hiển thị tại đây: [Sách mẫu](Final_book.pdf)

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, góc nhìn chuyên sâu mới nhất và các tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn.
