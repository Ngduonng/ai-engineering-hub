# Fine-tuning GRPO trên Fireworks Training API

Dự án này minh họa cách thực hiện Fine-tuning **Qwen3-8B** để trích xuất hóa đơn JSON có cấu trúc bằng GRPO (Group Relative Policy Optimization) thông qua Fireworks Training API. Vòng lặp huấn luyện chạy từ một notebook cục bộ. Mô hình được huấn luyện trên các GPU từ xa do Fireworks quản lý.

Mô hình sau khi Fine-tuning đạt **82% độ chính xác hợp lệ theo schema** trên tập đánh giá kiểm thử (held-out eval set), vượt qua cả Qwen3-8B gốc (62%) và GPT-4.1 (58%) trên cùng tác vụ.

![Eval Chart](eval_chart.png)

---

## Cài đặt và Thiết lập

**Lấy API Key**:
- [Fireworks AI](https://fireworks.ai) — cần cho việc huấn luyện và suy luận (inference). Yêu cầu quyền truy cập RLOR (training). Lưu dưới tên `FIREWORKS_API_KEY` trong tệp `.env`.
- [OpenRouter](https://openrouter.ai) — cần cho việc đánh giá mô hình gốc và GPT-4.1. Lưu dưới tên `OPENROUTER_API_KEY` trong tệp `.env`.

Tham khảo `.env.example` để biết cấu trúc của tệp. Bạn cũng sẽ cần ID tài khoản Fireworks của mình được lưu dưới tên `FIREWORKS_ACCOUNT_ID`.

**Clone kho lưu trữ Fireworks cookbook**:
```bash
git clone https://github.com/fw-ai/cookbook.git
```

**Cài đặt các thư viện phụ thuộc**:

Đảm bảo bạn đã cài đặt Python 3.10 trở lên.

```bash
uv venv
source .venv/bin/activate
uv pip install python-dotenv jsonschema openai fireworks-ai matplotlib
uv pip install -e "cookbook/training[training]"
uv pip install eval-protocol nest_asyncio
```

Chọn môi trường ảo vừa tạo làm kernel trong notebook.

**Chạy notebook**:

Mở và chạy `grpo_json_extraction.ipynb` từ đầu đến cuối. Notebook bao gồm:

1. Hàm phần thưởng (reward function) chấm điểm các kết quả JSON so với schema
2. Tải tập dữ liệu lên Fireworks
3. Vòng lặp huấn luyện GRPO trên các GPU từ xa
4. Đánh giá cơ sở (baseline eval) trên Qwen3-8B gốc
5. Đánh giá sau huấn luyện trên mô hình đã Fine-tuning
6. Đánh giá so sánh với GPT-4.1
7. Suy luận (inference) trên mô hình đã triển khai

---

## Agent Skill

Thư mục `agent-skill/grpo-finetune/` chứa một agent skill có thể tái sử dụng, đóng gói toàn bộ quy trình Fine-tuning GRPO — từ xác thực hàm phần thưởng, tải tập dữ liệu lên, huấn luyện đến suy luận — thành một kịch bản duy nhất có thể chạy ngay.

**Những gì được bao gồm**:

- `run_pipeline.py` — quy trình đầu-cuối (end-to-end): xác thực hàm phần thưởng, tải tập dữ liệu, chạy huấn luyện GRPO, đánh giá mô hình đã Fine-tuning và chạy suy luận mẫu
- `generate_reward.py` — xác thực rằng `reward.py` của bạn đáp ứng hợp đồng chấm điểm trước khi tiêu tốn bất kỳ chi phí GPU nào
- `agent_demo.py` — chạy mô hình đã triển khai và Fine-tuning trên các hóa đơn mẫu rồi in ra kết quả trích xuất có cấu trúc
- `SKILL.md` — định nghĩa skill cho Claude Code; mô tả thời điểm và cách kích hoạt skill

**Chạy quy trình**:

```bash
python agent-skill/grpo-finetune/run_pipeline.py \
    --train ./train_prompts.jsonl \
    --eval  ./eval_prompts.jsonl \
    --task  invoice-extraction \
    --output-id <your-model-id>
```

**Chỉ chạy suy luận** (nếu bạn đã triển khai sẵn mô hình):

```bash
python agent-skill/grpo-finetune/agent_demo.py invoices.txt \
    --deployment accounts/<account-id>/deployments/<your-model-id>
```

Các hóa đơn mẫu để kiểm thử nằm trong `invoices.txt`. Hãy thay thế chúng bằng dữ liệu của riêng bạn.

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ Sách điện tử Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật những hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn.
