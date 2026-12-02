# [Agent Phân tích Bán hàng (Sales Analytics Agent)](https://github.com/mindsdb/mindsdb)

Dự án này minh họa cách kết nối **MongoDB** và **HubSpot** trong MindsDB, thực hiện truy vấn chéo giữa chúng bằng SQL và sử dụng một **AI Agent** trên chính dữ liệu đó. Toàn bộ quy trình — từ việc tạo nguồn dữ liệu và chạy các truy vấn chéo cơ sở dữ liệu cho đến việc tạo và truy vấn một agent phân tích bán hàng qua SQL hoặc Python SDK — đều được hướng dẫn chi tiết trong `QUERY.md` và `main.py`.

---

## Thiết lập và cài đặt

**Lấy API Key / thông tin xác thực**:

- **HubSpot** — access token cho tích hợp HubSpot. Được sử dụng khi tạo cơ sở dữ liệu `hubspot_data`.
- **OpenAI** — API Key cho AI Agent. Được sử dụng trong bước `CREATE AGENT`.
- **MongoDB** — một chuỗi kết nối (connection string) demo được dùng trong `QUERY.md` cho nguồn dữ liệu MongoDB; hãy thay thế bằng chuỗi kết nối của riêng bạn nếu cần.

Lưu ý: Chúng tôi đã cung cấp sẵn các nguồn dữ liệu HubSpot và MongoDB từ phía mình, vì vậy bạn có thể bỏ qua bước tự tạo mới và sử dụng trực tiếp các nguồn chúng tôi đã cung cấp.

**Cài đặt các thư viện phụ thuộc**:

- **Docker** — bắt buộc để chạy MindsDB. Xem [Get Docker](https://docs.docker.com/get-docker/).
- **Python** (tùy chọn, dành cho ví dụ SDK) — Python 3.8 trở lên và `mindsdb_sdk`:
  ```bash
  pip install mindsdb_sdk
  ```

**Chạy bản demo**:

1. Khởi động MindsDB (HTTP API trên cổng 47334, MySQL trên cổng 47335):
   ```bash
   docker run --name mindsdb_container \
     -e MINDSDB_APIS=http,mysql \
     -p 47334:47334 -p 47335:47335 \
     mindsdb/mindsdb:latest
   ```
2. Làm theo từng bước trong **`QUERY.md`**. Tài liệu này bao gồm:
   - Tạo cơ sở dữ liệu MongoDB và HubSpot trong MindsDB
   - Hiển thị và truy vấn dữ liệu (SQL trên một cơ sở dữ liệu và chéo cơ sở dữ liệu)
   - Tạo `sales_agent` và truy vấn nó qua SQL
3. Tùy chọn: chạy **`python main.py`** để truyền phát (stream) kết quả từ agent bằng MindsDB Python SDK.

---

## Cập nhật thông tin qua Bản tin của chúng tôi

**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký bản tin của chúng tôi. Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay →](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork repository và gửi pull request với các cải tiến của bạn.
