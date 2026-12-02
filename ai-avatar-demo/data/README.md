# Thư mục Dữ liệu Tài liệu Zep

Thư mục này chứa dữ liệu (mẫu) được sử dụng cho knowledge graph của Zep.

## Các tệp tin

- **chunked-docs.json** - Dữ liệu mẫu đã được chia nhỏ (chunk) dùng để nạp vào knowledge graph của Zep.

## Sử dụng Dữ liệu của riêng bạn

Nếu bạn muốn sử dụng dữ liệu của riêng mình, bạn phải tạo một tệp `chunked-docs.json` có cấu trúc tương tự như tệp mẫu được cung cấp. Đảm bảo tệp được định dạng chính xác để phục vụ quá trình nạp dữ liệu.

## Nạp dữ liệu

Để nạp tệp `chunked-docs.json` vào knowledge graph của Zep:

```bash
python scripts/ingest_to_graph.py
```

Sau khi chạy script, hãy nhớ kiểm tra bảng điều khiển Zep và đợi vài phút để dữ liệu được xử lý hoàn toàn và sẵn sàng sử dụng.
