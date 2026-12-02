# Parlant Guidelines so với Prompt LLM truyền thống: Demo Agent Bảo hiểm Nhân thọ

Dự án này minh họa những ưu điểm của **cách tiếp cận có cấu trúc của Parlant** so với các Prompt LLM đơn khối (monolithic) truyền thống khi xây dựng các Agent hội thoại.

## Khởi động nhanh

**Terminal 1 - Khởi động server:**
```bash
uv run parlant_agent_server.py
```

**Terminal 2 - Chạy so sánh:**
```bash
uv run demo_comparison.py
```

## Các truy vấn Demo

Bản demo kiểm thử 5 kịch bản thực tế:
- Thay thế hợp đồng bảo hiểm kèm các cảnh báo quan trọng
- Tính toán mức bảo hiểm với các tham số cụ thể  
- Đánh giá tác động của tình trạng sức khỏe
- Chủ đề hỗn hợp với việc duy trì ranh giới hội thoại
- Ra quyết định khi có các quy tắc xung đột nhau

## Cấu trúc dự án

```
parlant-conversational-agent/
├── parlant_agent_server.py      # Parlant agent with tools & guidelines
├── demo_comparison.py            # Main comparison demo runner
├── traditional_llm_prompt.py     # Monolithic prompt approach
├── parlant_client_utils.py      # Parlant API client utilities
├── rich_table_formatter.py      # Beautiful console table rendering
└── pyproject.toml               # Project dependencies (uv)
```

## Cài đặt

```bash
uv sync  # Install dependencies
```

## Yêu cầu

- Python 3.10+ (bắt buộc cho Parlant)
- Trình quản lý gói `uv`
- OpenAI API Key trong tệp `.env`

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ Sách điện tử Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật những hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn. 
