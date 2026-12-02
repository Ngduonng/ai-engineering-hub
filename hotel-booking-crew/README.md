# Xây dựng đội ngũ AI Agent đặt phòng khách sạn sử dụng DeepSeek-R1

Trong hướng dẫn này, chúng ta sẽ xây dựng một đội ngũ đa tác tử (multi-agent crew) đặt phòng khách sạn chạy 100% cục bộ. Hệ thống giúp tìm kiếm các khách sạn tốt nhất với giá rẻ nhất cho bạn và sử dụng DeepSeek-R1 chạy trên máy cục bộ.

Hệ thống tích hợp [Browserbase](https://dub.sh/bb1) để tạo công cụ trình duyệt không giao diện (headless browser) cho các Agent và sử dụng CrewAI để điều phối đa tác tử.

### Cài đặt

Để đồng bộ các thư viện phụ thuộc, chạy lệnh:

```sh
uv sync
```

### Biến môi trường

Bạn cần thiết lập các biến môi trường sau:

```sh
BROWSERBASE_API_KEY=...
OPENAI_API_KEY=... (not required for locally running)
```
[Lấy Browserbase API Key tại đây](https://dub.sh/bb1)

OpenAI API Key chỉ cần thiết khi bạn chạy `app_openai.py`. `app.py` sử dụng DeepSeek chạy cục bộ với Ollama. ([hướng dẫn thiết lập LLM cục bộ](https://ollama.com/library/deepseek-r1))

Hãy đảm bảo các biến này được cấu hình chính xác trước khi chạy ứng dụng, sử dụng `.env.example` làm mẫu và tạo tệp `.env` của riêng bạn.

Chạy ứng dụng Streamlit bằng lệnh `streamlit run app.py`

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ Sách điện tử Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật những hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn.
