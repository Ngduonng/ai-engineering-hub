# KitOps MCP Server

Chúng ta sẽ triển khai một MCP server để điều phối KitOps nhằm quản lý và phân phối các mô hình machine learning. Các agent sẽ có thể kết nối để khám phá các công cụ dùng cho việc tạo, kiểm tra, push, pull và xóa ModelKit từ các remote registry như Jozu Hub.

Điều gì khiến ModelKit khác biệt?

Trong khi các Docker container đóng gói ứng dụng, ModelKit được thiết kế chuyên biệt cho các workflow AI/ML. Chúng giải quyết những thách thức đặc thù mà kỹ sư AI gặp phải khi di chuyển dự án giữa các môi trường.

Những lợi thế chính so với Docker truyền thống:

- Giải nén có chọn lọc các kit — bỏ qua việc pull những phần bạn không cần
- Đóng vai trò đồng thời như private model registry của riêng bạn
- Triển khai chỉ với một câu lệnh

Chúng ta sử dụng:

- [KitOps](https://kitops.org/) để quản lý phiên bản, đóng gói và phân phối các mô hình ML
- [Jozu Hub](https://jozu.ml/) làm remote registry để lưu trữ và chia sẻ ModelKit
- Cursor (MCP Host)

## Thiết lập

Thực hiện lần lượt từng bước sau:

### Cài đặt Kit CLI

Đây là tài liệu hướng dẫn tải xuống và cài đặt Kit CLI: [Kit CLI Installation](https://kitops.org/docs/cli/installation/) cho hệ điều hành của bạn.

Sau khi cài đặt Kit CLI, bạn có thể kiểm tra cài đặt bằng cách chạy:

```bash
kit version
```

### Tạo tệp .env

Tạo một tệp `.env` ở thư mục gốc của dự án với nội dung sau:

```env
JOZU_USERNAME=<your_jozu_hub_email>
JOZU_PASSWORD=<your_jozu_hub_account_password>
JOZU_NAMESPACE=<name_of_repository_in_jozu_hub>
```

Tất cả các giá trị đều gắn với tài khoản Jozu Hub của bạn. Nếu chưa có tài khoản Jozu, bạn có thể tạo tại [Jozu Hub](https://jozu.ml/).

Trong bản demo của chúng tôi, chúng tôi đã sử dụng ModelKit trên Jozu Hub này: [wine-class-prediction](https://jozu.ml/repository/sitammeur/wine-class-prediction/latest). Bạn cũng có thể sử dụng ModelKit này cho các thử nghiệm của mình.

### Cài đặt các gói phụ thuộc

```bash
uv sync
```

## Sử dụng MCP Server

Chạy MCP server với tệp cấu hình đã tạo dưới dạng `mcp.json` ở phạm vi toàn cục hoặc trong thư mục dự án hiện tại. Dưới đây là cấu hình MCP toàn cục để chạy server:

```json
{
  "mcpServers": {
    "kitops_mcp": {
      "command": "uv",
      "args": [
        "--directory",
        "/Users/akshay/Eigen/ai-engineering-hub/kitops-mcp",
        "run",
        "--with",
        "mcp",
        "server.py"
      ]
    }
  }
}
```

Tham khảo tệp `prompt.txt` để xem một số prompt bạn có thể dùng để tương tác với MCP server thông qua MCP host — trong trường hợp này là Cursor.

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Data Science khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Hãy thoải mái fork repository này và gửi pull request với những cải tiến của bạn.
