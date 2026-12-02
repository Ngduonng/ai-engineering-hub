# Pixeltable MCP Server

Chúng tôi đang xây dựng một giải pháp lưu trữ và điều phối dữ liệu đa phương thức hợp nhất dựa trên Pixeltable. Giải pháp này cho phép lưu trữ gia tăng, chuyển đổi, lập chỉ mục và điều phối dữ liệu đa phương thức của bạn—cung cấp một cách thức duy nhất, liền mạch để lưu trữ và tìm kiếm trên văn bản, hình ảnh, âm thanh và video.

Để minh họa cách sử dụng, chúng tôi đã tạo các MCP server trên nền hạ tầng Pixeltable cho các phương thức khác nhau và kết nối chúng với các Agent chạy bằng LLM cục bộ. Bạn cũng có thể sử dụng các server này như một phần trong giải pháp của riêng mình.

Cách thức hoạt động:

1.  **Gửi truy vấn**: Người dùng gửi một truy vấn thuộc bất kỳ phương thức nào (văn bản, hình ảnh, video hoặc âm thanh).
2.  **Định tuyến thông minh**: Một **Router Agent** phân loại truy vấn và chuyển tiếp đến agent chuyên trách phù hợp.
3.  **Thực thi chuyên trách**: **Specialist Agent** được chỉ định (Document, Image, Video hoặc Audio) sử dụng Pixeltable MCP server chuyên dụng của mình để thực thi tác vụ—có thể là lập chỉ mục, chèn dữ liệu hoặc tìm kiếm.
4.  **Tổng hợp phản hồi**: Kết quả đầu ra sau đó được chuyển đến **Synthesis Agent**.
5.  **Kết quả cuối cùng**: Agent cuối cùng này tinh chỉnh thông tin truy xuất được thành một phản hồi hoàn chỉnh, thân thiện với người dùng.

Chúng tôi sử dụng:

- [Pixeltable](https://docs.pixeltable.com) làm hạ tầng dữ liệu AI đa phương thức
- [CrewAI](https://docs.crewai.com) để điều phối đa agent
- [Ollama](https://ollama.com) để chạy các mô hình ngôn ngữ lớn cục bộ

## Thiết lập

Thực hiện lần lượt từng bước sau:

### Tạo tệp .env

Tạo một tệp `.env` trong thư mục gốc của dự án với nội dung sau:

```env
OPENAI_API_KEY=<your_openai_api_key>
```

### Tải xuống Ollama

Tải xuống và cài đặt [Ollama](https://ollama.com/download) cho hệ điều hành của bạn. Ollama được sử dụng để chạy các mô hình ngôn ngữ lớn cục bộ.

Ví dụ, trên Linux, bạn có thể sử dụng lệnh sau:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Kéo mô hình cần thiết:

```bash
ollama pull gemma3
```

### Cài đặt các thư viện phụ thuộc

```bash
uv sync
```

## Chạy MCP Server

Để chạy cả 4 Pixeltable MCP server (audio, video, image và doc), hãy thực thi lệnh docker compose sau:

```bash
docker compose --env-file .env up --build
```

Mỗi dịch vụ chạy trên cổng được chỉ định riêng (8080 cho audio, 8081 cho video, 8082 cho image, 8083 cho doc).

## Sử dụng MCP Server

Các Pixeltable server của chúng ta đã sẵn sàng, giờ là lúc tích hợp các MCP server làm công cụ bên trong CrewAI!

Chúng ta sẽ tạo các crew gồm các agent liên kết với từng Pixeltable MCP server tương ứng để khám phá và thực thi công cụ. Tiếp theo, chúng ta sẽ sử dụng CrewAI flow để điều phối một hệ thống đa phương thức, đa agent có khả năng thực hiện các tác vụ phức tạp như lập chỉ mục âm thanh và video, tìm kiếm hình ảnh theo ngữ nghĩa và nhiều hơn nữa.

Vui lòng tham khảo notebook `crewai_mcp.ipynb` để biết hướng dẫn chi tiết và mã nguồn đầy đủ nhằm xây dựng CrewAI flow được mô tả ở trên.

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Hãy thoải mái fork repository này và gửi pull request với các cải tiến của bạn.
