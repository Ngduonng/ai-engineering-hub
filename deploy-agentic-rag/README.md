# Agentic RAG API riêng tư 100%

Đây là một API đơn giản sử dụng CrewAI và LitServe để tạo một Agentic RAG API hoàn toàn riêng tư (100% private).

## Cách sử dụng

1. Clone repository
2. Cài đặt các thư viện phụ thuộc:

```bash
pip install crewai crewai-tools litserve
```

Tải xuống Ollama và chạy lệnh sau để tải mô hình Qwen3:

```bash
ollama pull qwen3
```

3. Chạy server:

```bash
python server.py
```

4. Chạy client:

```bash
python client.py --query "What is the Qwen3?"
```

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận miễn phí eBook Data Science** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi đăng ký bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, kiến thức chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork repository và gửi pull request với các cải tiến của bạn.