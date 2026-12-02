# {{crew_name}} Crew

Chào mừng bạn đến với dự án {{crew_name}} Crew, được vận hành bởi [crewAI](https://crewai.com). Template này được thiết kế để giúp bạn thiết lập một hệ thống AI đa tác nhân (multi-agent AI) một cách dễ dàng, tận dụng framework mạnh mẽ và linh hoạt do crewAI cung cấp. Mục tiêu của chúng tôi là giúp các AI Agent của bạn cộng tác hiệu quả trên các tác vụ phức tạp, tối đa hóa trí tuệ và năng lực tập thể của chúng.

## Cài đặt

Đảm bảo bạn đã cài đặt Python >=3.10 <3.13 trên hệ thống. Dự án này sử dụng [UV](https://docs.astral.sh/uv/) để quản lý dependency và xử lý gói, mang lại trải nghiệm thiết lập và thực thi liền mạch.

Đầu tiên, nếu bạn chưa cài đặt, hãy cài đặt uv:

```bash
pip install uv
```

Tiếp theo, điều hướng đến thư mục dự án của bạn và cài đặt các dependency:

(Tùy chọn) Khóa các dependency và cài đặt chúng bằng lệnh CLI:
```bash
crewai install
```

### Tùy chỉnh

**Thêm `OPENAI_API_KEY` của bạn vào tệp `.env`**

- Chỉnh sửa `src/book_writing_flow/config/agents.yaml` để định nghĩa các Agent của bạn
- Chỉnh sửa `src/book_writing_flow/config/tasks.yaml` để định nghĩa các tác vụ của bạn
- Chỉnh sửa `src/book_writing_flow/crew.py` để thêm logic, công cụ và các tham số cụ thể của riêng bạn
- Chỉnh sửa `src/book_writing_flow/main.py` để thêm đầu vào tùy chỉnh cho các Agent và tác vụ của bạn

## Chạy dự án

Để khởi chạy đội ngũ AI Agent của bạn và bắt đầu thực thi tác vụ, hãy chạy lệnh sau từ thư mục gốc của dự án:

```bash
crewai run
```

Lệnh này khởi tạo book_writing_flow Crew, tập hợp các Agent và giao cho chúng các tác vụ như đã định nghĩa trong cấu hình của bạn.

Ví dụ này, nếu giữ nguyên không chỉnh sửa, sẽ chạy và tạo một tệp `report.md` chứa kết quả nghiên cứu về các LLM trong thư mục gốc.

## Tìm hiểu về Crew của bạn

book_writing_flow Crew bao gồm nhiều AI Agent, mỗi Agent có vai trò, mục tiêu và công cụ riêng biệt. Các Agent này cộng tác trong một chuỗi tác vụ được định nghĩa tại `config/tasks.yaml`, tận dụng các kỹ năng tập thể để đạt được những mục tiêu phức tạp. Tệp `config/agents.yaml` mô tả năng lực và cấu hình của từng Agent trong crew của bạn.

## Hỗ trợ

Để được hỗ trợ, đặt câu hỏi hoặc gửi phản hồi về {{crew_name}} Crew hoặc crewAI:

- Truy cập [tài liệu của chúng tôi](https://docs.crewai.com)
- Liên hệ với chúng tôi qua [kho lưu trữ GitHub](https://github.com/joaomdmoura/crewai)
- [Tham gia Discord của chúng tôi](https://discord.com/invite/X4JWnZnxPb)
- [Trò chuyện với tài liệu của chúng tôi](https://chatg.pt/DWjSBZn)

Hãy cùng tạo nên những điều kỳ diệu với sức mạnh và sự đơn giản của crewAI.
