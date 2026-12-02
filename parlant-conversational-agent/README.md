# Agent Hội thoại Phê duyệt Khoản vay với Parlant

Một AI Agent hội thoại tuân thủ quy trình được xây dựng bằng [Parlant](https://github.com/emcie-co/parlant) nhằm hướng dẫn khách hàng qua quy trình phê duyệt khoản vay có cấu trúc.

## Tổng quan

Dự án này minh họa một chatbot dịch vụ tài chính giúp khách hàng điều hướng quy trình đăng ký khoản vay. Agent sử dụng hành trình dựa trên trạng thái (state-based journey) để hướng dẫn người dùng qua các bước kiểm tra điều kiện, thu thập tài liệu và quy trình phê duyệt, đồng thời đảm bảo tuân thủ các tiêu chuẩn dịch vụ tài chính bằng các mẫu hành vi tất định (deterministic) và dựa trên quy tắc.

## Cài đặt

1. **Yêu cầu tiên quyết**:
- Python 3.12 +

2. **Cài đặt các thư viện phụ thuộc:**
    Trước tiên, cài đặt `uv` và thiết lập môi trường:
    ```bash
    # MacOS/Linux
    curl -LsSf https://astral.sh/uv/install.sh | sh

    # Windows
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```

    Cài đặt các thư viện phụ thuộc:
    ```bash
    # Create a new directory for our project
    uv init research-assistant
    cd research-assistant

    # Create virtual environment and activate it
    uv venv
    source .venv/bin/activate  # MacOS/Linux

    .venv\Scripts\activate     # Windows

    # Install dependencies
    uv sync
    ```

3. Thiết lập biến môi trường:
```bash
# Create a .env file with your configuration
cp .env.example .env
```

## Cách sử dụng

Chạy ứng dụng chính:
```bash
uv run loan_approval.py
```

Lệnh này sẽ khởi động máy chủ Parlant cục bộ trên cổng 8800 với agent phê duyệt khoản vay đã được cấu hình và sẵn sàng xử lý tương tác của khách hàng.

![](parlant-chat.png)

## Luồng Phê duyệt Khoản vay

Agent tuân theo một hành trình hội thoại có cấu trúc để xử lý đơn đăng ký khoản vay:

```mermaid
stateDiagram-v2
    N0: Determine the type of loan user is interested in
    N1: Ask them to provide income and loan related details
    N2: Use the tool check_eligibility
    N3: Inform them that they are not qualified for the loan and ask them if they are interested in other types of loans
    N4: Ask them to provide their tax returns and recent pay stubs
    N5: Use the tool process_documents
    N6: Ask them to use our Online Portal to submit their documents, or contact a Loan Specialist at our Customer Care Phone Number for assistance
    N7: Inform them that their application has been approved and a Loan Specialist will review their information and contact them shortly
    [*] --> N0
    N0 --> N1: The customer specified the type of loan
    N1 --> N2
    N2 --> N3: The customer is not eligible for the loan
    N2 --> N4: The customer is eligible for the loan
    N4 --> N5
    N5 --> N6: The documents are either invalid, missing or not uploaded correctly
    N5 --> N7: Documents are successfully uploaded
    N7 --> [*]
    N6 --> [*]
    N3 --> [*]
style N0 fill:#006e53,stroke:#ffffff,stroke-width:2px,color:#ffffff
style N1 fill:#006e53,stroke:#ffffff,stroke-width:2px,color:#ffffff
style N2 fill:#ffeeaa,stroke:#ffeeaa,stroke-width:2px,color:#dd6600
style N3 fill:#006e53,stroke:#ffffff,stroke-width:2px,color:#ffffff
style N4 fill:#006e53,stroke:#ffffff,stroke-width:2px,color:#ffffff
style N5 fill:#ffeeaa,stroke:#ffeeaa,stroke-width:2px,color:#dd6600
style N6 fill:#006e53,stroke:#ffffff,stroke-width:2px,color:#ffffff
style N7 fill:#006e53,stroke:#ffffff,stroke-width:2px,color:#ffffff
```

## Các thành phần chính

### Công cụ (Tools)
- **`check_eligibility`**: Xác thực khả năng tín dụng của khách hàng dựa trên điểm tín dụng, thu nhập và số tiền vay
- **`process_documents`**: Mô phỏng việc xác thực tài liệu đối với tờ khai thuế và phiếu lương
- **`get_current_rates`**: Lấy lãi suất hiện tại theo địa điểm
- **`get_loan_types`**: Trả về các sản phẩm cho vay hiện có

### Năng lực của Agent
- Hiểu thuật ngữ chuyên ngành tài chính
- Tuân thủ các hướng dẫn về giới hạn tư vấn tài chính
- Quản lý luồng hội thoại có cấu trúc
- Các giao thức chuyển giao cho nhân viên hỗ trợ (human handoff)

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận miễn phí một cuốn eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request với các cải tiến của bạn.
