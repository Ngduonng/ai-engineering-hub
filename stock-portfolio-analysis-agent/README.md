# AI Agent Phân tích Danh mục Cổ phiếu

Dự án này minh họa cách xây dựng một AI Agent phát trực tiếp (stream) quy trình phân tích danh mục đầu tư theo thời gian thực. Được xây dựng với CrewAI (backend) và React/Next.js (frontend), giao thức AG-UI Protocol của CopilotKit cho phép người dùng theo dõi trực tiếp quá trình agent lấy dữ liệu cổ phiếu, tính toán phân bổ và tạo ra các nhận định chuyên sâu.

**Ngăn xếp công nghệ (Tech stack):**
- [React](https://react.dev) + [Next.js](https://nextjs.org) cho giao diện người dùng frontend
- [FastAPI](https://fastapi.tiangolo.com) + [Uvicorn](https://www.uvicorn.org) cho backend API
- [CopilotKit](https://github.com/CopilotKit/CopilotKit) + AG UI Protocol để stream các sự kiện của agent
- [CrewAI](https://github.com/crewAIInc/crewAI) cho workflow của agent
- [yfinance](https://github.com/ranaroussi/yfinance) và [pandas](https://pandas.pydata.org) cho dữ liệu và phân tích thị trường

## Cài đặt

1. **Cài đặt các thư viện phụ thuộc**:
   ```bash
   uv sync
   
   # Install frontend dependencies
   cd frontend
   npm install
   cd ..
   ```

2. **Biến môi trường**:
   - `agent/.env` (backend):
     ```env
     OPENAI_API_KEY=your-key
     ```
   - `frontend/.env` (frontend):
     ```env
     OPENAI_API_KEY=your-openai-key
     NEXT_PUBLIC_CREWAI_URL=http://127.0.0.1:8000/crewai-agent
     ```

3. **Cấu hình Backend URL (tùy chọn)**:
   Frontend mặc định backend chạy ở cục bộ (local). Nếu bạn thay đổi host/port, hãy cập nhật cấu hình gọi API ở frontend cho phù hợp.

4. **Chạy ứng dụng**:
   ```bash
   # Start backend
   uv run python agent/main.py

   # In another terminal, start frontend
   cd frontend
   npm run dev
   ```

## Hướng dẫn sử dụng

1. **Mở giao diện người dùng (UI)**:
   - Truy cập `http://localhost:3000`.

2. **Chạy phân tích cổ phiếu**:
   - Sử dụng ô prompt/nhập liệu trên giao diện để yêu cầu phân tích danh mục đầu tư (ví dụ: "Analyze AAPL and MSFT with $10k each").
   - Theo dõi tiến trình trực tiếp: tin nhắn, lời gọi công cụ (tool calls) và kết quả trung gian được stream vào giao diện thông qua các sự kiện AG UI Protocol.

3. **Xem kết quả**:
   - Xem tóm tắt phân bổ, biểu đồ và các nhận định được hiển thị bởi các thành phần frontend.

## Ghi chú phát triển
- Nếu trình soạn thảo của bạn báo thiếu import, hãy đảm bảo nó trỏ đến đúng môi trường Python nơi bạn đã cài đặt các thư viện phụ thuộc (`uv`, `venv`, `conda`, v.v.). Khuyến nghị chạy `uv sync` tại thư mục gốc của repo, nhưng bất kỳ trình quản lý môi trường Python tiêu chuẩn nào cũng đều hoạt động.
- Ứng dụng FastAPI nằm trong `agent/main.py`; logic workflow cốt lõi nằm trong `agent/stock_analysis.py`.



## 📬 Cập nhật thông tin mới nhất qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, góc nhìn chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp
Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng mở issue hoặc gửi PR.