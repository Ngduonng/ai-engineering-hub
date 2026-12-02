# So sánh các mô hình suy luận bằng Opik

Ứng dụng này so sánh khả năng suy luận của các mô hình tiên tiến (frontier models) khác nhau bằng các chỉ số G-Eval của Opik. Ứng dụng cho phép người dùng đặt câu hỏi suy luận cho hai mô hình cùng lúc và đánh giá phản hồi của chúng trên nhiều khía cạnh. Cả hai mô hình chạy song song cạnh nhau, mang lại sự so sánh công bằng về khả năng suy luận của chúng. Hệ thống đánh giá phản hồi bằng các chỉ số suy luận tùy chỉnh và cung cấp bảng so sánh hiệu suất chi tiết cùng trực quan hóa rõ ràng.

Chúng tôi sử dụng:

- LiteLLM để điều phối mô hình
- Opik để đánh giá và giám sát (observability) với G-Eval
- Streamlit cho giao diện người dùng (UI)
- OpenRouter để truy cập nhiều mô hình AI

---

## Cài đặt và Thiết lập

Đảm bảo bạn đã cài đặt Python 3.12 trở lên trên hệ thống.

Cài đặt các thư viện phụ thuộc:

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
2. Nhập câu hỏi suy luận của bạn vào giao diện trò chuyện
3. Xem phản hồi được tạo ra từ cả hai mô hình đặt cạnh nhau
4. Tùy chọn thêm câu trả lời tham chiếu (reference answer) ở thanh bên để đối chiếu
5. Nhấn vào "Evaluate Reasoning Responses" để đánh giá các phản hồi bằng Opik
6. Xem các chỉ số đánh giá so sánh hiệu suất suy luận của cả hai mô hình

## Các chỉ số đánh giá

Ứng dụng đánh giá các phản hồi suy luận bằng bốn chỉ số toàn diện được cung cấp bởi G-Eval của Opik:

### 1. **Suy luận logic (Logical Reasoning)** 
Đánh giá tính mạch lạc và hợp lệ của các bước logic và kết luận. Xem xét:
- Tính nhất quán về mặt logic xuyên suốt phản hồi
- Nhận diện các ngụy biện logic hoặc mâu thuẫn  
- Tính hợp lệ của các kết luận rút ra từ tiền đề
- Cấu trúc và mạch suy luận tổng thể

### 2. **Độ chính xác thực tế (Factual Accuracy)**
Đánh giá tính đúng đắn của các khẳng định thực tế và thông tin. Xem xét:
- Độ chính xác của các thông tin thực tế được đưa ra trong phản hồi
- Phát hiện thông tin gây hiểu lầm hoặc sai lệch
- Các khẳng định có được chứng minh hoặc giải thích thỏa đáng hay không
- Độ tin cậy của các nguồn thông tin nếu được đề cập

### 3. **Tính mạch lạc (Coherence)**
Đo lường mức độ tổ chức tốt và rõ ràng của phản hồi. Xem xét:
- Cách tổ chức và cấu trúc tổng thể của phản hồi
- Sự chuyển tiếp rõ ràng giữa các ý tưởng và khái niệm
- Tính rõ ràng và dễ đọc của văn phong
- Phản hồi có tuân theo trình tự logic hay không

### 4. **Độ sâu phân tích (Depth of Analysis)**
Đánh giá mức độ kỹ lưỡng và chiều sâu của quá trình suy luận. Xem xét:
- Độ sâu và tính toàn diện của phần phân tích được cung cấp
- Minh chứng cho tư duy phản biện và góc nhìn sâu sắc
- Có xem xét nhiều khía cạnh khi phù hợp hay không
- Phản hồi có vượt ra khỏi những nhận xét bề mặt hay không

Mỗi chỉ số được chấm trên thang điểm từ 0-10, với cách diễn giải chung như sau:

- **0-2**: Vấn đề nghiêm trọng (ngụy biện logic, sai sót thực tế, cấu trúc kém, phân tích hời hợt)
- **3-5**: Thực hiện ở mức cơ bản với nhiều khoảng trống đáng kể
- **6-8**: Hiệu suất tốt với một vài lỗi nhỏ
- **9-10**: Hiệu suất xuất sắc, đáp ứng tất cả các tiêu chí

**Điểm tổng thể (overall score)** được tính bằng trung bình cộng của bốn chỉ số này, với ngưỡng đạt là 7.0 (70%).

## Tính năng chính

- **So sánh song song**: So sánh phản hồi từ hai mô hình suy luận khác nhau cùng một lúc
- **Streaming thời gian thực**: Xem phản hồi được tạo ra theo thời gian thực
- **Đánh giá toàn diện**: Bốn chỉ số suy luận riêng biệt giúp đánh giá kỹ lưỡng
- **Đối chiếu tham chiếu**: Tùy chọn so sánh với câu trả lời tham chiếu để có ngữ cảnh đánh giá tốt hơn
- **Phân tích trực quan**: Biểu đồ rõ ràng và phân tích chi tiết kết quả đánh giá
- **Linh hoạt mô hình**: Dễ dàng chuyển đổi giữa các mô hình AI khác nhau thông qua lựa chọn thả xuống

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ Sách điện tử Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật những hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn.