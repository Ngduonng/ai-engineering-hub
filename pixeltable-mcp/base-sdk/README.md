# Máy chủ MCP Pixeltable

Đây là một máy chủ MCP (Model-Client-Protocol) đơn giản đóng gói xung quanh Pixeltable SDK, cung cấp một API tiện lợi để làm việc với hạ tầng dữ liệu đa phương thức của Pixeltable.

## Clone kho lưu trữ
`gh repo clone pixeltable/mcp-server-pixeltable`

## Thiết lập Docker

### Xây dựng Docker image
```bash
docker build -t pixeltable-mcp-server .
```

### Chạy Docker container
```bash
docker run -p 8080:8080 pixeltable-mcp-server
```

Lệnh này sẽ khởi động máy chủ MCP trên cổng 8080, cho phép truy cập tại `http://localhost:8080`.

## Thêm công cụ vào Cursor
1. Đi tới cài đặt Cursor MCP
2. Chọn Add MCP > Add Name > Type = 'SSE'
3. Đối với URL, nhập: `http://localhost:8080/sse`

## Cách thay thế: Cài đặt Cục bộ

Nếu bạn muốn chạy máy chủ cục bộ mà không dùng Docker:

```bash
pip install pixeltable mcp
```

Sau đó chạy máy chủ:
```bash
python server.py
```

Lưu ý rằng bạn sẽ cần một MCP client để tương tác với máy chủ.
