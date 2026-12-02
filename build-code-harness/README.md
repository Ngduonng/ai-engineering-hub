# Xây dựng Claude Code Harness bằng CrewAI

Dự án này xây dựng lại harness của các coding-agent phổ biến (Claude Code, v.v.) từ đầu: có khả năng khám phá, chỉnh sửa, kiểm thử và báo cáo về một tác vụ sửa lỗi thực tế, với lập kế hoạch (planning), bộ nhớ (memory), tạo điểm kiểm tra (checkpointing), sandbox và phê duyệt có sự tham gia của con người (human-in-the-loop) được xây dựng từng lớp một.

- [E2B](https://e2b.dev) được sử dụng để thực thi shell và Python trong sandbox.
- [CrewAI](https://docs.crewai.com/) để xây dựng Agentic Workflow phân cấp.
- [OpenRouter](https://openrouter.ai/models), làm nhà cung cấp LLM nền tảng.

---

## Thiết lập và cài đặt

**Lấy E2B API Key**:

- Truy cập [E2B](https://e2b.dev) và đăng ký tài khoản.
- Tạo một API Key mới từ bảng điều khiển (dashboard) của bạn.
- Lưu vào tệp `.env` (sau khi đổi tên `.env.example` thành `.env`).

```
E2B_API_KEY="..."
```

**Lấy OpenRouter API Key** (hoặc bất kỳ khóa nhà cung cấp nào được LiteLLM hỗ trợ):

- Truy cập [OpenRouter](https://openrouter.ai) và đăng ký tài khoản.
- Tạo một API Key mới.

```
OPENROUTER_API_KEY="..."
MODEL="openrouter/anthropic/claude-sonnet-4-6"
```

**Lấy OpenAI API Key** (chỉ dùng cho memory, không dùng cho các Agent hay planner):

- `memory=True` đang được bật cho crew này và hệ thống memory của CrewAI cần một mô hình Embedding để chuyển văn bản thành vector trước khi có thể lưu hoặc truy xuất bất cứ thứ gì.
- Theo mặc định, trình nhúng (embedder) đó là `text-embedding-3-large` của OpenAI, bất kể bản thân các Agent đang chạy trên nhà cung cấp nào, vì vậy khóa này là bắt buộc mặc dù mọi lệnh gọi LLM khác trong dự án đều đi qua OpenRouter.
- Truy cập [OpenAI](https://platform.openai.com/account/api-keys) và tạo một khóa.
- Nếu bạn không muốn thêm nhà cung cấp thứ hai, hãy trỏ crew sang một embedder khác (`embedder={"provider": "ollama", ...}` là một tùy chọn được CrewAI ghi nhận trong tài liệu [memory](http://docs.crewai.com/edge/en/concepts/memory)), hoặc tắt `memory=True`.

```
OPENAI_API_KEY="..."
```

**Cài đặt các Dependency**:
Đảm bảo bạn đã cài đặt Python 3.11 trở lên và [uv](https://docs.astral.sh/uv/).

```bash
uv sync
```

---

## Chạy dự án

Cuối cùng, di chuyển vào thư mục này:

```
cd build-code-harness
```

và chạy dự án bằng lệnh sau:

```bash
uv run python code_harness.py
```

Tác vụ có `human_input=True`, vì vậy quá trình chạy sẽ tạm dừng sau khi có câu trả lời và chờ bạn phê duyệt trên terminal trước khi hoàn tất.

`checkpoint=True` ghi tiến trình vào `./.checkpoints/` sau mỗi tác vụ hoàn thành; có thể xóa an toàn giữa các lần chạy và nên thêm vào `.gitignore`.

## Kiểm thử mẫu

Kho lưu trữ demo trong `workspace/` đi kèm với hai lỗi thực tế (thiếu kiểm tra thấu chi trong `withdraw` và `transfer` cộng tiền vào nhầm tài khoản) cùng bộ kiểm thử pytest bắt đầu với 3 thất bại / 2 đạt. Một lần chạy đầy đủ sẽ khám phá mã nguồn, chỉ sửa phần triển khai và đưa bộ kiểm thử lên 5 đạt.

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, góc nhìn chuyên sâu mới nhất và các tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)
[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn.
