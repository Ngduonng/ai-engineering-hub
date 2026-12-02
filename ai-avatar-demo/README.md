# Bản demo AI Avatar sử dụng Zep

Một trợ lý AI hội thoại được vận hành bởi knowledge graph của [Zep](https://www.getzep.com/), tích hợp LLM tùy chỉnh và avatar Anam AI—tạo ra các cuộc hội thoại tự nhiên với bộ nhớ và khả năng phản hồi theo ngữ cảnh.

Chúng tôi sử dụng:

- [Zep](https://www.getzep.com/) để quản lý bộ nhớ hội thoại và knowledge graph
- Anam AI để tạo tương tác giọng nói và avatar chân thực
- OpenRouter với Minimax M2 (LLM)
- FastAPI cho backend streaming
- Streamlit để đóng gói logic vào một giao diện người dùng tương tác

## Kiến trúc

![Architecture Diagram](assets/architecture.gif)

## Thiết lập

Chạy các lệnh sau tại thư mục gốc của dự án

### Cài đặt các thư viện phụ thuộc

```bash
uv sync
```

### Cấu hình Môi trường

Tạo một tệp `.env` ở thư mục gốc của dự án, tương tự như `.env.example`, và thêm các API key của bạn:

[Lấy Zep API key của bạn tại đây](https://www.getzep.com/)

### Nạp dữ liệu

Để đưa dữ liệu của bạn vào knowledge graph:

```bash
python scripts/ingest_to_graph.py
```

### Chạy ứng dụng

Khởi động máy chủ backend:

```bash
uvicorn backend:app --port 8000 --reload
```

Trong một terminal riêng biệt, khởi động frontend:

```bash
streamlit run app.py
```

## Cách sử dụng

1. Nhập tên phiên (session) duy nhất của bạn ở thanh bên (sidebar)
2. Nhấp vào "Initialize New Session" để tạo một phiên Zep
3. Nhấp vào "Start Conversation" để tương tác với avatar
4. Trợ lý sử dụng ngữ cảnh từ knowledge graph và lịch sử hội thoại để đưa ra phản hồi được cá nhân hóa

Lưu ý: Để hiểu rõ hơn về Zep, chúng tôi khuyên bạn nên xem qua Jupyter notebook (`zep_demo.ipynb`) được cung cấp tại thư mục gốc của dự án.

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận ngay một cuốn eBook Khoa học Dữ liệu MIỄN PHÍ** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các hướng dẫn, phân tích chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Hãy thoải mái fork kho lưu trữ này và gửi pull request kèm theo các cải tiến của bạn.
