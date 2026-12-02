# Chuyển đổi BẤT KỲ trang web nào thành API bằng Firecrawl

Dự án này cho phép bạn chuyển đổi BẤT KỲ trang web nào thành một API bằng Firecrawl.
- [Firecrawl](https://www.firecrawl.dev/i/api) được sử dụng để thu thập dữ liệu (scrape) các trang web.
- Streamlit được sử dụng để tạo giao diện web cho dự án.


---
## Cài đặt và Thiết lập

**Lấy Firecrawl API Key**:
- Truy cập [Firecrawl](https://www.firecrawl.dev/i/api) và đăng ký một tài khoản.
- Sau khi có tài khoản, vào trang API Key và sao chép API key của bạn.
- Dán API key của bạn bằng cách tạo một tệp `.env` như sau:

```
FIRECRAWL_API_KEY=your_api_key
```

**Cài đặt các thư viện phụ thuộc**:
   Đảm bảo bạn đã cài đặt Python 3.11 trở lên.
   ```bash
   pip install streamlit firecrawl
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