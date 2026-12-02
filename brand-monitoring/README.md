# Workflow giám sát thương hiệu sử dụng DeepSeek-R1, CrewAI và BrightData

Dự án này triển khai một hệ thống giám sát thương hiệu tự động sử dụng các AI Agent. Chúng tôi sử dụng các công cụ sau để xây dựng hệ thống:
- [Bright Data](https://brdta.com/dailydoseofds) được sử dụng để thu thập dữ liệu web.
- CrewAI để xây dựng Agentic Workflow.
- DeepSeek-R1 làm LLM.

Kết quả giám sát thương hiệu được minh họa tại đây: [Kết quả mẫu](brand-monitoring-demo.mp4)

---
## Thiết lập và cài đặt

**Lấy BrightData API Key**:
- Truy cập [Bright Data](https://brdta.com/dailydoseofds) và đăng ký tài khoản.
- Chọn "Proxies & Scraping" và tạo một "SERP API" mới
- Chọn "Native proxy-based access"
- Bạn sẽ tìm thấy username và password của mình ở đó.
- Lưu chúng vào tệp `.env` trong thư mục `src/` (sau khi đổi tên tệp `.env.example` thành `.env`)

```
BRIGHT_DATA_USERNAME="..."
BRIGHT_DATA_PASSWORD="..."
```

- Đồng thời lấy Bright Data API Key từ bảng điều khiển (dashboard) của bạn.

```
BRIGHT_DATA_API_KEY="..."
```

**Thiết lập Ollama**:
   ```bash
   # setup ollama on linux 
   curl -fsSL https://ollama.com/install.sh | sh
   # pull deepseek-r1 model
   ollama pull deepseek-r1
   ```


**Cài đặt các Dependency**:
   Đảm bảo bạn đã cài đặt Python 3.11 trở lên.
   ```bash
   pip install ollama crewai crewai-tools streamlit
   ```

---

## Chạy dự án

Cuối cùng, di chuyển vào thư mục này:
```
cd brand_monitoring_flow/src
```

và chạy dự án bằng lệnh sau:

```bash
streamlit run brand_monitoring_app.py
```

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, góc nhìn chuyên sâu mới nhất và các tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn.
