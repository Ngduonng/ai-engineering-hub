# So sánh các mô hình sinh mã sử dụng Opik

Ứng dụng này so sánh khả năng sinh mã của các mô hình tiên tiến (frontier models) khác nhau — mà bạn có thể chọn từ menu thả xuống — bằng các chỉ số đánh giá của Opik. Ứng dụng cho phép người dùng nạp mã nguồn từ một kho lưu trữ GitHub làm ngữ cảnh và tạo mã mới dựa trên ngữ cảnh đó. Cả hai mô hình chạy song song cạnh nhau để đưa ra sự so sánh công bằng về năng lực. Cuối cùng, hệ thống đánh giá cả hai mô hình dựa trên các chỉ số mã nguồn tùy chỉnh và cung cấp bảng so sánh hiệu năng chi tiết với trực quan hóa rõ ràng, gọn gàng.

Chúng tôi sử dụng:

- LiteLLM để điều phối
- Opik để đánh giá và quan sát hệ thống (observability)
- Gitingest để nạp mã nguồn
- Streamlit cho giao diện người dùng (UI)

---

## Thiết lập và cài đặt

Đảm bảo bạn đã cài đặt Python 3.12 trở lên trên hệ thống.

Cài đặt các dependency:

```bash
uv sync
```

Sao chép `.env.example` thành `.env` và cấu hình các biến môi trường sau:

```
OPENAI_API_KEY=your_openai_api_key_here
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

Tìm tệp `.opik.config` trong thư mục gốc và thiết lập thông tin xác thực tương ứng cho Opik.

Chạy ứng dụng Streamlit:

```bash
streamlit run app.py
```

## Cách sử dụng

1. Chọn các mô hình bạn muốn so sánh từ menu thả xuống
2. Nhập URL kho lưu trữ GitHub vào thanh bên (sidebar)
3. Nhấn "Ingest Repository" để tải ngữ cảnh của kho lưu trữ
4. Nhập Prompt sinh mã của bạn vào khung trò chuyện
5. Xem mã nguồn được tạo từ cả hai mô hình đặt cạnh nhau
6. Nhấn vào "Evaluate Code" để đánh giá mã nguồn bằng Opik
7. Xem các chỉ số đánh giá so sánh hiệu năng của cả hai mô hình

## Các chỉ số đánh giá

Ứng dụng đánh giá mã nguồn được tạo bằng ba chỉ số toàn diện được cung cấp bởi G-Eval của Opik:

- **Code Correctness**: Đánh giá tính đúng đắn về mặt chức năng của mã nguồn được tạo

- **Code Readability**: Đo lường mức độ dễ hiểu và dễ bảo trì của mã nguồn

- **Best Practices**: Đánh giá mức độ tuân thủ các tiêu chuẩn lập trình và các phương pháp hay nhất (best practices)

Mỗi chỉ số được chấm trên thang điểm 0-10, với cách diễn giải chung như sau:

- 0-2: Có vấn đề nghiêm trọng hoặc mã không hoạt động được
- 3-5: Triển khai cơ bản nhưng còn nhiều thiếu sót đáng kể
- 6-8: Triển khai tốt, chỉ có các vấn đề nhỏ
- 9-10: Triển khai xuất sắc, đáp ứng mọi tiêu chí

Điểm tổng thể được tính bằng trung bình cộng của ba chỉ số này.

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, góc nhìn chuyên sâu mới nhất và các tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn.
