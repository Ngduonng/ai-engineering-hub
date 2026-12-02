# Bản demo Zep Observations

Tìm hiểu chuyên sâu về cách tính năng Observations của Zep phát hiện các mẫu hành vi từ dữ liệu đồ thị tri thức (knowledge graph).

## Dự án này làm gì

Nạp dữ liệu khởi tạo (seed) vào đồ thị tri thức Zep với ba cuộc hội thoại hỗ trợ thương mại điện tử của một người dùng tên Maya, sau đó kiểm tra những Observations mà Zep tạo ra từ dữ liệu đó.

Ba cuộc hội thoại mô phỏng việc Maya mua các sản phẩm công thái học trong suốt bốn tuần:

| Cuộc hội thoại | Sản phẩm | Nội dung được đề cập |
|---|---|---|
| Hội thoại 1 | Bàn đứng (Standing desk) | Đau lưng, văn phòng tại nhà |
| Hội thoại 2 | Ghế công thái học (Ergonomic chair) | Đau lưng, đệm tựa thắt lưng, đi làm |
| Hội thoại 3 | Đệm lót ghế ô tô (Car seat cushion) | Đệm tựa thắt lưng, đi làm |

## Điều kiện tiên quyết

- Python 3.10+
- Một Zep API key ([lấy tại đây](https://www.getzep.com/))
- **Gói Flex Plus hoặc Enterprise** (Tính năng Observations không khả dụng ở các gói thấp hơn)

## Cài đặt

```bash
git clone https://github.com/patchy631/ai-engineering-hub.git
cd zep-observations

pip install -r requirements.txt

export ZEP_API_KEY="your-api-key"
```

## Hướng dẫn sử dụng

**Bước 1: Nạp dữ liệu vào đồ thị**

```bash
python seed.py
```

Lệnh này tạo ra một người dùng, ba luồng hội thoại và thêm các tin nhắn vào từng luồng.

**Bước 2: Chờ 20-30 phút**

Công cụ quan sát (observation engine) của Zep chạy dưới dạng tiến trình nền. Nó kiểm tra dữ liệu mới mỗi 10 phút và xử lý các đồ thị đã ở trạng thái chờ (idle) ít nhất 30 phút.

**Bước 3: Kiểm tra kết quả**

```bash
python check.py
```

Lệnh này in ra mọi observation, dữ kiện (fact) và thực thể (entity) mà Zep đã tạo từ dữ liệu được nạp.

## Cơ chế hoạt động của tính năng observation

Pipeline observation của Zep là một quy trình gồm hai giai đoạn:

1. **Phân cụm tất định (Deterministic clustering).** Mọi dữ kiện trong đồ thị được rút gọn thành một chữ ký (cặp thực thể + loại quan hệ). Các tập (episode) có chung chữ ký sẽ được liên kết với nhau. Các thành phần liên thông của đồ thị tập này trở thành các ứng viên observation. Không có mô hình ML nào tham gia vào bước này.

2. **Tóm tắt có ràng buộc bằng LLM (Constrained LLM summarization).** Một lần gọi LLM duy nhất sẽ nhận các thực thể, tập và loại quan hệ của cụm, rồi viết tên và bản tóm tắt. LLM không bao giờ quyết định những gì được nhóm lại — nó chỉ mô tả những gì thuật toán đã tìm thấy trước đó.

---

## 📬 Cập nhật thông tin mới nhất qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, góc nhìn chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)
[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork kho lưu trữ này và gửi pull request kèm theo các cải tiến của bạn.