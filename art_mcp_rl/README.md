# MCP-RL: Huấn luyện AI Agent làm chủ máy chủ MCP bằng Học tăng cường

Trong hướng dẫn này, chúng ta sẽ huấn luyện một LLM agent trở thành chuyên gia sử dụng máy chủ MCP (Model Context Protocol) thông qua học tăng cường (reinforcement learning). Thay vì chỉ kết nối mô hình với các công cụ và hy vọng nó tự tìm ra cách dùng, chúng ta sử dụng [framework ART của OpenPipe](https://github.com/OpenPipe/ART) để mô hình thực hành sử dụng các công cụ đó hàng nghìn lần. Bằng cách này, mô hình sẽ học được chiến lược nào hiệu quả và chiến lược nào không.

Một mô hình nhỏ 3B học cách khám phá schema cơ sở dữ liệu, viết các câu lệnh SQL JOIN chính xác và trả lời các câu hỏi nhiều bước—những kỹ năng mà mô hình gốc chưa từng có sẵn.

## Những gì chúng ta sẽ xây dựng

- Một máy chủ MCP tùy chỉnh (FastMCP + SQLite) với cơ sở dữ liệu công ty chứa các phòng ban, nhân viên và dự án
- Một pipeline huấn luyện MCP-RL hoàn chỉnh sử dụng ART (Agent Reinforcement Trainer) và GRPO
- RULER để chấm điểm phần thưởng tự động — không cần dữ liệu gán nhãn thủ công
- Một agent đã được huấn luyện có khả năng kết nối chuỗi nhiều công cụ một cách đáng tin cậy để trả lời các câu hỏi phức tạp về cơ sở dữ liệu

## Bộ công nghệ

- [OpenPipe ART](https://github.com/OpenPipe/ART): Framework RL để huấn luyện LLM agent với GRPO
- [RULER](https://art.openpipe.ai/features/ruler): LLM đóng vai trò giám khảo (LLM-as-judge) để chấm điểm phần thưởng tự động
- Mô hình nền tảng Qwen 2.5 3B Instruct cho RL fine-tuning


## Máy chủ MCP

`mcp_server.py` khởi chạy một máy chủ MCP cục bộ với 3 bảng và 3 công cụ:

| Công cụ | Mô tả |
|------|-------------|
| `list_tables()` | Khám phá các bảng hiện có |
| `describe_table(table_name)` | Lấy thông tin schema và cột |
| `run_query(sql)` | Thực thi các truy vấn SELECT chỉ đọc |

Cơ sở dữ liệu chứa dữ liệu công ty có liên kết với nhau (phòng ban, nhân viên, dự án), buộc agent phải học cách suy luận nhiều bước, khám phá schema trước khi viết truy vấn, sử dụng JOIN giữa các bảng và xử lý lỗi một cách mượt mà.

## Bắt đầu

### Yêu cầu tiên quyết

- Google Colab với GPU T4 (hoặc bất kỳ môi trường nào có VRAM từ 16GB trở lên)
- OpenRouter API key (để tạo kịch bản và đánh giá với RULER)

### Thiết lập

1. **Thiết lập API key của bạn** trong notebook:
```python
import os
os.environ["OPENROUTER_API_KEY"] = "your-key-here"
```

2. **Chạy notebook**: Notebook sẽ xử lý toàn bộ quá trình cài đặt, khởi động máy chủ và huấn luyện.


## Cách hoạt động

1. Máy chủ MCP chạy cục bộ với một cơ sở dữ liệu SQLite
2. ART tạo ra các kịch bản huấn luyện là những câu hỏi cơ sở dữ liệu đa dạng với độ phức tạp khác nhau
3. Agent thử nghiệm từng kịch bản nhiều lần (rollouts), tương tác với máy chủ MCP
4. RULER chấm điểm mỗi lần thử bằng cách so sánh các quỹ đạo (trajectories) mà không cần bất kỳ dữ liệu gán nhãn nào
5. GRPO cập nhật trọng số mô hình để củng cố các chiến lược tốt và loại bỏ các chiến lược kém hiệu quả
6. Qua mỗi lần lặp, agent ngày càng thành thạo hơn trong việc sử dụng công cụ

## Mẹo để đạt kết quả tốt hơn

- Làm giàu phần mô tả công cụ với thông tin schema thực tế trước khi tạo kịch bản, nếu không LLM tạo kịch bản có nguy cơ bịa ra (hallucinate) tên bảng giả
- Lưu ý cho GPU T4: Sử dụng `float16` thay vì `bf16`, và giữ `max_seq_length` ở mức 4096-8192
- Nếu mô hình bịa ra lỗi, hãy tăng cường system prompt để nêu rõ rằng cơ sở dữ liệu đang hoạt động bình thường và luôn phải sử dụng các công cụ
- Tăng số lượng rollouts (6-8) nếu điểm số RULER không có sự phân hóa. GRPO cần các điểm số có sự khác biệt để học

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận ngay một cuốn eBook Khoa học Dữ liệu MIỄN PHÍ** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các hướng dẫn, phân tích chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn.
