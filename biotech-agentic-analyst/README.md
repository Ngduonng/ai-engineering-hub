# Chuyên viên Phân tích Sinh học Công nghệ Agentic (Biotech Agentic Analyst)

Một workflow agentic để phân tích các bài báo khoa học: trích xuất các hình vẽ/biểu đồ (figures) từ tệp PDF bằng Mistral OCR 4, sau đó chạy luồng agentic CrewAI để tạo thông tin phân tích có cấu trúc — phát hiện chính, ý nghĩa sinh học, điểm nổi bật định lượng và các thẻ cơ sở tri thức — cho từng hình.

Chúng tôi sử dụng:

- [CrewAI](https://docs.crewai.com/) để điều phối đa agent (Flow + Crew)
- [Mistral OCR 4](https://docs.mistral.ai/models/model-cards/ocr-4-0) để chuyển đổi PDF và trích xuất hình ảnh/biểu đồ
- [Mistral](https://mistral.ai/) làm nhà cung cấp LLM
- [Streamlit](https://streamlit.io/) cho giao diện người dùng tương tác

## Cách hoạt động

1. Tải lên một tệp PDF khoa học
2. Mistral OCR 4 chạy với đầu ra có cấu trúc của Document AI để nhận diện và trích xuất tất cả hình vẽ, nhãn trục và chú thích chỉ trong một lượt
3. Một CrewAI Flow cùng Analyst agent tạo ra thông tin phân tích có cấu trúc cho từng hình:
   - Loại biểu đồ và phát hiện chính
   - Các biến và điều kiện được so sánh
   - Các điểm nổi bật định lượng
   - Ý nghĩa sinh học
   - Các thẻ cơ sở tri thức (Knowledge-base tags)
4. Kết quả được hiển thị trong giao diện Streamlit kèm ảnh thu nhỏ của các hình

## Thiết lập

### Tạo tệp .env

Tạo một tệp `.env` trong thư mục gốc với nội dung sau:

```env
MISTRAL_API_KEY=<your_mistral_api_key>
```

### Cài đặt các thư viện phụ thuộc

```bash
uv sync
source .venv/bin/activate
```

Trên Windows (PowerShell):

```powershell
uv sync
.venv\Scripts\activate.ps1
```

## Chạy ứng dụng Streamlit

```bash
streamlit run app.py
```

Mở URL hiển thị trong terminal (ví dụ: `http://localhost:8501`). Tải lên một tệp PDF khoa học ở thanh bên (sidebar) và nhấp vào **Run Analysis** để kích hoạt toàn bộ workflow.

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận ngay một cuốn eBook Khoa học Dữ liệu MIỄN PHÍ** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các hướng dẫn, phân tích chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Hãy thoải mái fork kho lưu trữ này và gửi pull request kèm theo các cải tiến của bạn.
