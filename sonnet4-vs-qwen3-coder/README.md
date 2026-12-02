# So sánh Claude Sonnet 4 và Alibaba Qwen3-Coder trong tác vụ tạo mã nguồn bằng DeepEval

Ứng dụng này so sánh khả năng tạo mã nguồn giữa Claude Sonnet 4 và Alibaba Qwen3-Coder bằng các chỉ số của DeepEval. Ứng dụng cho phép người dùng nạp mã nguồn từ một kho lưu trữ GitHub làm ngữ cảnh và tạo mã mới dựa trên ngữ cảnh đó. Cả hai mô hình chạy song song cạnh nhau, mang lại sự so sánh công bằng về năng lực của chúng. Cuối cùng, DeepEval đánh giá cả hai mô hình theo các chỉ số mã nguồn tùy chỉnh và cung cấp bảng so sánh hiệu suất chi tiết với biểu đồ trực quan rõ ràng, gọn gàng.

Chúng tôi sử dụng:
- LiteLLM để điều phối
- DeepEval để đánh giá
- Gitingest để nạp mã nguồn
- Streamlit cho giao diện người dùng

---
## Cài đặt và Thiết lập

Đảm bảo bạn đã cài đặt Python 3.12 trở lên trên hệ thống của mình.

Cài đặt các thư viện phụ thuộc:
```bash
uv sync
```

Sao chép `.env.example` thành `.env` và cấu hình các biến môi trường sau:
```
ANTHROPIC_API_KEY=your_anthropic_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

Chạy ứng dụng Streamlit:
```bash
streamlit run app.py
```

## Hướng dẫn sử dụng

1. Nhập URL kho lưu trữ GitHub vào thanh bên (sidebar)
2. Nhấp vào "Ingest Repository" để tải ngữ cảnh của kho lưu trữ
3. Nhập prompt tạo mã nguồn của bạn vào khung trò chuyện
4. Xem mã nguồn được tạo bởi cả hai mô hình đặt cạnh nhau
5. Nhấp vào "Evaluate Code" để đánh giá mã nguồn bằng DeepEval
6. Xem các chỉ số đánh giá so sánh hiệu suất của cả hai mô hình

## Các chỉ số đánh giá

Ứng dụng đánh giá mã nguồn được tạo bằng ba chỉ số toàn diện do DeepEval cung cấp:

- **Code Correctness (Tính đúng đắn của mã)**: Đánh giá tính đúng đắn về mặt chức năng của mã nguồn được tạo

- **Code Readability (Khả năng đọc hiểu mã)**: Đo lường mức độ dễ hiểu và dễ bảo trì của mã nguồn

- **Best Practices (Tuân thủ chuẩn mực tốt nhất)**: Đánh giá mức độ tuân thủ các tiêu chuẩn lập trình và các thực hành tốt nhất (best practices)

Mỗi chỉ số được chấm trên thang điểm từ 0-10, với cách diễn giải chung như sau:
- 0-2: Có lỗi nghiêm trọng hoặc mã không hoạt động
- 3-5: Triển khai cơ bản nhưng còn nhiều thiếu sót đáng kể
- 6-8: Triển khai tốt với một vài lỗi nhỏ
- 9-10: Triển khai xuất sắc, đáp ứng mọi tiêu chí

Điểm tổng thể được tính bằng trung bình cộng của ba chỉ số này.

---

## 📬 Cập nhật thông tin mới nhất qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, góc nhìn chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork kho lưu trữ này và gửi pull request kèm theo các cải tiến của bạn.