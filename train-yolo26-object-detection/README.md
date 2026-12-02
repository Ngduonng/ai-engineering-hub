# Huấn luyện Mô hình Phát hiện Đối tượng YOLO26 trên Tập Dữ liệu Tùy chỉnh

Dự án này minh họa cách fine-tune một checkpoint **YOLO26m** trên tập dữ liệu phát hiện đối tượng tùy chỉnh bằng Ultralytics, tải trực tiếp tập dữ liệu từ Roboflow Universe và theo dõi các thử nghiệm bằng Comet ML. Toàn bộ quy trình làm việc — từ suy luận với mô hình huấn luyện sẵn (pre-trained) đến đánh giá và trực quan hóa trên tập kiểm thử (test-set) — được trình bày trong một Jupyter notebook duy nhất.

---

## Cài đặt và Thiết lập

**Lấy API Key**:

- [Roboflow](https://roboflow.com/) — cần thiết để tải tập dữ liệu. Lưu dưới tên `ROBOFLOW_API_KEY` trong tệp `.env`.
- [Comet ML](https://www.comet.com/) — cần thiết để theo dõi thử nghiệm. Lưu dưới tên `api_key` trong tệp `.comet.config`.

Tham khảo các tệp `.env.example` và `.comet.config.example` để xem cấu trúc tệp.

**Cài đặt các thư viện phụ thuộc**:

Đảm bảo bạn đã cài đặt Python 3.12 trở lên.

```bash
uv sync
```

Chọn môi trường ảo Python ở trên làm kernel trong notebook.

**Chạy notebook**:

Mở và chạy `train_yolo26_object_detection.ipynb` từ đầu đến cuối. Notebook bao gồm:

1. Suy luận YOLO26 huấn luyện sẵn trên một ảnh mẫu
2. Tải tập dữ liệu từ Roboflow Universe (phát hiện cú đấm boxing)
3. Fine-tuning YOLO26 kèm ghi log bằng Comet ML
4. Đánh giá (Validation) trên checkpoint tốt nhất
5. Suy luận và dự đoán có gắn nhãn trên tập kiểm thử

---

## 📬 Cập nhật thông tin mới nhất qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, góc nhìn chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork kho lưu trữ này và gửi pull request kèm theo các cải tiến của bạn.