# AI Agent Hỗ trợ Khách hàng Hội thoại

Một trợ lý hỗ trợ khách hàng dạng hội thoại được xây dựng trên conversational flows của CrewAI. Một LLM router điều hướng từng tin nhắn đến đúng nhánh xử lý phù hợp (tra cứu đơn hàng xác định, trả lời RAG dựa trên chính sách đổi trả, hoặc một crew tìm kiếm web trực tiếp), và trạng thái hội thoại được duy trì xuyên suốt các lượt để các câu hỏi nối tiếp và đại từ tham chiếu được hiểu chính xác. Flow đang chạy sẽ stream tới giao diện chat tùy chỉnh thông qua giao thức AG-UI.

Chúng tôi sử dụng:

- [CrewAI](https://docs.crewai.com/) để điều phối đa tác nhân (conversational flow, router và các crew)
- [AG-UI](https://docs.ag-ui.com/) để stream Agent đang chạy tới trình duyệt
- [CopilotKit](https://docs.copilotkit.ai/) cho React chat runtime
- [OpenRouter](https://openrouter.ai/) làm nhà cung cấp LLM
- [Exa](https://exa.ai/) cho tìm kiếm web trực tiếp
- [Next.js](https://nextjs.org/) cho frontend
- [FastAPI](https://fastapi.tiangolo.com/) + [Uvicorn](https://www.uvicorn.org/) cho máy chủ Agent

## Cách thức hoạt động

1. Mở giao diện chat và gửi tin nhắn về một đơn hàng, việc đổi trả hoặc câu hỏi vận chuyển
2. Một router LLM (`gpt-4o-mini`) phân loại tin nhắn vào một trong các nhánh (route) của flow. Danh mục route được tự động xây dựng từ docstring của từng trình xử lý
3. Route khớp sẽ xử lý lượt hội thoại:
   - **ORDER_LOOKUP**: tra cứu xác định trong cơ sở dữ liệu đơn hàng (trạng thái, đơn vị vận chuyển, mã theo dõi, ngày giao dự kiến); không dùng Agent
   - **RETURN_POLICY**: một Crew một Agent chạy RAG thực tế trên cơ sở tri thức chính sách đổi trả và trả lời bằng ngôn ngữ tự nhiên
   - **RESEARCH**: một Crew hai Agent (nhà nghiên cứu và người truyền đạt) sử dụng tìm kiếm web Exa cho các điều kiện thực tế trực tiếp (chậm trễ vận chuyển, thời tiết) và viết lại kết quả cho khách hàng
   - **converse**: phản hồi hội thoại thông thường cho mọi trường hợp khác, trả lời từ lịch sử khi có thể
4. Trạng thái hội thoại (mã đơn hàng gần nhất, lịch sử tin nhắn) được lưu giữ qua các lượt trong cùng một phiên, nhờ đó các đại từ và câu hỏi nối tiếp được phân giải chính xác ("Đơn đó tới nơi chưa?", "Mã đơn hàng lúc nãy là gì nhỉ?")
5. Flow stream qua AG-UI tới giao diện chat tùy chỉnh (xây dựng trên runtime của CopilotKit) trên trình duyệt

> **Phạm vi bản demo:** cơ sở dữ liệu đơn hàng, cơ sở tri thức chính sách đổi trả và tìm kiếm web đóng vai trò mô phỏng các hệ thống thực tế. Không có bước xác thực người dùng, nên `ORDER_LOOKUP` sẽ tra cứu bất kỳ mã đơn hàng hợp lệ nào được nhập vào khung chat. Bản dựng cho môi trường sản xuất (production) cần giới hạn việc tra cứu đơn hàng theo khách hàng đã xác thực và trả về cùng một phản hồi "không tìm thấy" cho cả đơn hàng không tồn tại lẫn đơn hàng không có quyền truy cập.

## Thiết lập

### Tạo tệp .env

Tạo một tệp `.env` trong thư mục gốc với nội dung sau:

```env
OPENROUTER_API_KEY=<your_openrouter_api_key>
EXA_API_KEY=<your_exa_api_key>
```

### Cài đặt các Dependency

Backend (Python 3.12, qua [uv](https://docs.astral.sh/uv/)):

```bash
uv sync
source .venv/bin/activate
```

Trên Windows (PowerShell):

```powershell
uv sync
.venv\Scripts\activate.ps1
```

Frontend (Node.js):

```bash
cd frontend
npm install
```

## Chạy ứng dụng

Khởi động backend (phục vụ flow tại `http://127.0.0.1:8000/conversation`):

```bash
uvicorn server:app --port 8000
```

Trong terminal thứ hai, khởi động frontend:

```bash
cd frontend
npm run dev
```

Mở URL hiển thị trên terminal (ví dụ: `http://localhost:3000`). Hỏi về một đơn hàng (thử mã đơn `4471`), việc đổi trả hoặc sự cố chậm giao hàng để kích hoạt từng route.

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, góc nhìn chuyên sâu mới nhất và các tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/js.png)](https://join.dailydoseofds.com)

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ này và gửi pull request kèm theo các cải tiến của bạn.
