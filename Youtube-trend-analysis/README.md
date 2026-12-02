# Phân tích Xu hướng YouTube với CrewAI và BrightData

Dự án này triển khai hệ thống Phân tích Xu hướng YouTube với CrewAI và BrightData.
- [Bright Data](https://brdta.com/dailydoseofds) được sử dụng để thu thập dữ liệu (scrape) các video YouTube.
- CrewAI được sử dụng để phân tích bản chép lời (transcript) của các video và tạo bản tóm tắt.
- Streamlit được sử dụng để tạo giao diện web cho dự án.


---
## Cài đặt và Thiết lập

**Lấy BrightData API Key**:
- Truy cập [Bright Data](https://brdta.com/dailydoseofds) và đăng ký một tài khoản.
- Sau khi có tài khoản, vào trang API Key và sao chép API key của bạn.
- Dán API key của bạn bằng cách tạo một tệp `.env` như sau:

```
BRIGHT_DATA_API_KEY=your_api_key
```

**Thiết lập Ollama**:
   ```bash
   # setup ollama on linux 
   curl -fsSL https://ollama.com/install.sh | sh
   # pull llama 3.2 model
   ollama pull llama3.2 
   ```


**Cài đặt các thư viện phụ thuộc**:
   Đảm bảo bạn đã cài đặt Python 3.11 trở lên.
   ```bash
   pip install streamlit ollama crewai crewai-tools
   ```

---

## Chạy dự án

Cuối cùng, chạy dự án bằng lệnh sau:

```bash
streamlit run app.py
```



---

## 📬 Cập nhật thông tin mới nhất qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, góc nhìn chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork kho lưu trữ này và gửi pull request kèm theo các cải tiến của bạn.