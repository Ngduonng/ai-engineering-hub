---
title: README
emoji: 🐠
colorFrom: yellow
colorTo: gray
sdk: static
pinned: false
---

# Cuộc thi Hackathon cuối cùng của nhân loại (năm 2025)

<img src="https://github.com/huggingface/skills/raw/main/assets/banner.png" alt="Humanity's Last Hackathon (of 2025)" width="100%">

Chào mừng bạn đến với cuộc thi hackathon của chúng tôi!

Cho dù bạn là một kỹ sư ML trang bị tận răng, một lập trình viên NLP cổ điển, hay một "vibe coder" đam mê AGI, hackathon này sẽ là một thử thách đầy cam go! Chúng ta sẽ sử dụng những coding agent mới nhất và mạnh mẽ nhất để nâng tầm AI mã nguồn mở. Xét cho cùng, **tại sao lại dùng tháng 12 để thư giãn bên người thân, khi bạn có thể giải quyết bài toán AI cho toàn nhân loại?** Đùa chút thôi, hackathon này không phải để học kỹ năng từ con số không hay chia nhỏ mọi thứ thành những thành phần đơn giản nhất. Đây là nơi để hợp tác, xuất xưởng sản phẩm và tạo ra sự khác biệt cho cộng đồng mã nguồn mở.

## Chúng ta đang xây dựng gì

Trong suốt bốn tuần, chúng ta sẽ sử dụng các coding agent để nâng tầm hệ sinh thái AI mã nguồn mở:

- **Tuần 1** — Đánh giá mô hình và xây dựng bảng xếp hạng phân tán
- **Tuần 2** — Tạo các dataset chất lượng cao cho cộng đồng  
- **Tuần 3** — Fine-tune và chia sẻ các mô hình trên Hub
- **Tuần 4** — Cùng nhau bứt tốc về đích

Mỗi đóng góp đều nhận được điểm kinh nghiệm (XP). Những người đóng góp hàng đầu sẽ có tên trên bảng xếp hạng. Người chiến thắng sẽ nhận được giải thưởng!

Dưới đây là lịch trình:

| Ngày | Sự kiện | Liên kết |
|------|---------|----------|
| 02/12 (Thứ Hai) | Phát hành Nhiệm vụ Tuần 1 | [Đánh giá một Hub Model](02_evaluate-hub-model.md) |
| 04/12 (Thứ Tư) | Livestream 1 | [Q&A 1](https://youtube.com/live/rworGSh-Rgk?feature=share) |
| 09/12 (Thứ Hai) | Phát hành Nhiệm vụ Tuần 2 | [Xuất bản một Hub Dataset](03_publish-hub-dataset.md) |
| 11/12 (Thứ Tư) | Livestream 2 | TBA |
| 16/12 (Thứ Hai) | Phát hành Nhiệm vụ Tuần 3 | [Supervised Fine-Tuning](04_sft-finetune-hub.md) |
| 18/12 (Thứ Tư) | Livestream 3 | TBA |
| 23/12 (Thứ Hai) | Cộng đồng bứt tốc Tuần 4 | TBA |
| 31/12 (Thứ Ba) | Kết thúc Hackathon | TBA |

## Bắt đầu

### 1. Tham gia Tổ chức

Tham gia [hf-skills](https://huggingface.co/organizations/hf-skills/share/KrqrmBxkETjvevFbfkXeezcyMbgMjjMaOp) trên Hugging Face. Đây là nơi các đóng góp của bạn được theo dõi và cập nhật lên bảng xếp hạng.

### 2. Thiết lập Coding Agent của bạn

Sử dụng bất kỳ coding agent nào bạn thích:

- **Claude Code** — `claude` trong terminal của bạn
- **Codex** — `codex` CLI
- **Gemini CLI** — `gemini` trong terminal của bạn
- **Cursor / Windsurf** — Các agent tích hợp trong IDE
- **Mã nguồn mở** — aider, continue, v.v.

Các skill trong kho lưu trữ này hoạt động với bất kỳ agent nào có thể đọc hướng dẫn markdown và chạy script Python. Để cài đặt các skill, hãy làm theo hướng dẫn trong [README](../README.md).

### 3. Lấy HF Token của bạn

Hầu hết các nhiệm vụ yêu cầu Hugging Face token có quyền ghi (write access):

```bash
# mac/linux
curl -LsSf https://hf.co/cli/install.sh | bash

# windows
powershell -ExecutionPolicy ByPass -c "irm https://hf.co/cli/install.ps1 | iex"

# Login (creates/stores your token)
hf auth login
```

Bước này sẽ thiết lập biến môi trường `HF_TOKEN` của bạn.

### 4. Clone kho lưu trữ Skills

```bash
git clone https://github.com/huggingface/skills.git
cd skills
```

Trỏ coding agent của bạn đến cấu hình tương ứng. Kiểm tra [README](../README.md) để xem hướng dẫn cách sử dụng các skill với coding agent của bạn.

## Nhiệm vụ đầu tiên của bạn

**Tuần 1 đã bắt đầu!** Truy cập [02_evaluate-hub-model.md](02_evaluate-hub-model.md) để bắt đầu đánh giá các mô hình và leo lên bảng xếp hạng.

<iframe
	src="https://hf-skills-hacker-leaderboard.hf.space"
	frameborder="0"
	width="850"
	height="450"
></iframe>

[Bảng xếp hạng](https://hf-skills-hacker-leaderboard.hf.space)

## Kiếm XP

Mỗi nhiệm vụ có ba cấp độ:

| Cấp độ | Yêu cầu | XP |
|--------|---------|----|
| 🐢 | Hoàn thành các phần cơ bản | 50-75 XP |
| 🐕 | Đi sâu hơn với nhiều tính năng hơn | 100-125 XP |
| 🦁 | Tạo ra sản phẩm thực sự ấn tượng | 200-225 XP |

Bạn có thể hoàn thành nhiều cấp độ và hoàn thành cùng một nhiệm vụ nhiều lần với các model/dataset/space khác nhau.

## Nhận trợ giúp

- [Discord](https://discord.com/channels/879548962464493619/1442881667986624554) — Tham gia Hugging Face Discord để được hỗ trợ theo thời gian thực
- [Livestreams](https://www.youtube.com/@HuggingFace/streams) — Các buổi livestream hàng tuần với hướng dẫn chi tiết và Hỏi đáp (Q&A)
- [Issues](https://github.com/huggingface/skills/issues) — Mở issue trong kho lưu trữ này nếu bạn gặp khó khăn

Để tham gia Hackathon, hãy tham gia tổ chức trên Hub và thiết lập coding agent của bạn. 

Sẵn sàng chưa? Cùng bắt tay vào xây dựng AI thôi nào. 🚀
