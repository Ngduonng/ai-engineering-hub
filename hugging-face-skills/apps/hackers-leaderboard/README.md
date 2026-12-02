---
title: Hackers Leaderboard
emoji: 🏆
colorFrom: purple
colorTo: pink
sdk: gradio
sdk_version: 5.50.0
app_file: app.py
pinned: false
---

# Bảng xếp hạng Hackers (Hackers Leaderboard)

Theo dõi mức độ tương tác từ tổ chức [hf-skills](https://huggingface.co/hf-skills) cho bảng xếp hạng hackathon.

## Cách tính điểm

Đơn giản và công bằng - **1 điểm cho mỗi hoạt động**:

| Hoạt động | Điểm |
|-----------|------|
| 💬 Mở một cuộc thảo luận | 1 |
| 📝 Đăng một bình luận | 1 |
| 🔀 Mở một PR | 1 |
| 📦 Sở hữu/tạo một repo | 1 |

## Scripts

### Thu thập điểm

```bash
# Collect org activity only
HF_TOKEN=$HF_TOKEN python collect_points.py

# Also scan trending repos for member PRs/discussions
HF_TOKEN=$HF_TOKEN python collect_points.py --scan-external

# Scan only specific repo types
HF_TOKEN=$HF_TOKEN python collect_points.py --scan-external --repo-type models
HF_TOKEN=$HF_TOKEN python collect_points.py --scan-external --repo-type models datasets

# Push to HF dataset
HF_TOKEN=$HF_TOKEN python collect_points.py --scan-external --push-to-hub

# Custom output
python collect_points.py --output my_leaderboard.json --repo-id my-org/my-dataset
```

### Tùy chọn

| Cờ (Flag) | Mô tả |
|-----------|-------|
| `--scan-external` | Quét các repo thịnh hành trên toàn Hub để tìm hoạt động của thành viên |
| `--repo-type` | Lọc quét bên ngoài theo: `models`, `datasets`, `spaces` |
| `--push-to-hub` | Đẩy kết quả lên HF dataset |
| `--repo-id` | Repo dataset đích (mặc định: `hf-skills/hackers-leaderboard`) |
| `--output` | Đường dẫn tệp JSON đầu ra cục bộ |

### Chạy ứng dụng

```bash
HF_TOKEN=$HF_TOKEN python app.py
```

## API

Trình thu thập (collector) sẽ quét:
- Tất cả các model, dataset và space trong tổ chức
- Tất cả các cuộc thảo luận và PR trên các repo đó
- Tất cả các bình luận trong các cuộc thảo luận

Kết quả được lưu dưới dạng JSONL để dễ dàng sử dụng làm dataset.

## Định dạng đầu ra

```json
{
  "username": "user123",
  "total_points": 15,
  "discussions_opened": 3,
  "comments_made": 8,
  "prs_opened": 2,
  "repos_owned": 2
}
```
