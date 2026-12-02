# So sánh Claude Sonnet 4.5 vs Minimax M2 vs Kimi K2 vs Gemini 3.0 trong sinh mã nguồn bằng Opik

Ứng dụng này so sánh khả năng sinh mã nguồn của các mô hình tiên tiến khác nhau (MiniMax-M2, Kimi-K2, Claude Sonnet 4.5 và Gemini 3.0) mà bạn có thể chọn từ menu thả xuống, sử dụng các chỉ số đánh giá của Opik. Ứng dụng cho phép người dùng nạp mã nguồn từ một GitHub repository làm ngữ cảnh và sinh mã mới dựa trên ngữ cảnh đó. Cả hai mô hình chạy song song cạnh nhau, mang lại sự so sánh công bằng về năng lực của chúng. Cuối cùng, ứng dụng đánh giá cả hai mô hình dựa trên các chỉ số mã nguồn tùy chỉnh và cung cấp bảng so sánh hiệu năng chi tiết với hình ảnh trực quan gọn gàng, rõ ràng.

## Tech Stack

- **[LiteLLM](https://github.com/BerriAI/litellm)** - Để điều phối và quản lý mô hình
- **[Opik by Comet](https://www.comet.com/)** - Để xây dựng pipeline đánh giá sử dụng G-Eval
- **[OpenRouter](https://openrouter.ai/)** - Để truy cập các mô hình tiên tiến như MiniMax-M2, Gemini 3.0, Kimi-K2 và Claude Sonnet 4.5
- **[Gitingest](https://gitingest.com/)** - Để nạp mã nguồn từ các GitHub repository
- **[Streamlit](https://streamlit.io/)** - Cho giao diện người dùng trực quan

## Các mô hình được hỗ trợ

Ứng dụng này hỗ trợ so sánh nhiều mô hình tiên tiến có thể truy cập qua OpenRouter:

- **MiniMax-M2**: Sở hữu cửa sổ ngữ cảnh 200k (tối đa 128k output token) với thông lượng ~100 TPS. Mang lại tỷ lệ trí tuệ trên chi phí tốt nhất, cho phép triển khai thực tế ở quy mô lớn. Hiện đang miễn phí cho các nhà phát triển trên toàn thế giới trong thời gian giới hạn.
- **Kimi-K2**: Mô hình hiệu năng cao cho việc sinh mã nguồn từ Moonshot AI
- **Claude Sonnet 4.5**: Mô hình tiên tiến từ Anthropic
- **Gemini 3.0**: Mô hình mới nhất và tiên tiến từ Google, chuyên sâu về lập trình, suy luận, v.v.

Bạn cũng sẽ được tìm hiểu về **G-Eval** và cách xây dựng các chỉ số đánh giá tùy chỉnh thông qua dự án này.

---

## Thiết lập và Cài đặt

Đảm bảo bạn đã cài đặt Python 3.12 trở lên trên hệ thống của mình.

Cài đặt các gói phụ thuộc:

```bash
uv sync
```

Sao chép `.env.example` sang `.env` và cấu hình các biến môi trường sau:

```
OPENAI_API_KEY=your_openai_api_key_here
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

**Lưu ý**: 
- Cần OpenRouter API key để truy cập các mô hình như MiniMax-M2, Gemini 3.0, Kimi-K2 và Claude Sonnet 4.5
- Cần OpenAI API key để làm mô hình LLM đánh giá (judge) trong G-Eval cho các chỉ số đánh giá

Tìm tệp `.opik.config` trong thư mục gốc và thiết lập thông tin xác thực tương ứng của bạn cho Opik.

Chạy ứng dụng Streamlit:

```bash
streamlit run app.py
```

## Workflow

![Application workflow diagram of step-by-step code generation and evaluation pr](assets/workflow.gif)

Dưới đây là cách ứng dụng hoạt động theo từng bước:

### 0️⃣ Tải API Key

Truy cập các mô hình như MiniMax-M2, Gemini 3.0, Kimi-K2 và Claude Sonnet 4.5 thông qua OpenRouter. MiniMax-M2 cung cấp thông lượng ~100 TPS và có khả năng mở rộng cho nhu cầu doanh nghiệp. Lưu các key OpenRouter và OpenAI của bạn vào tệp `.env`.

![](assets/api_keys.png)

### 1️⃣ Nạp GitHub Repository

Sử dụng GitIngest để chuyển đổi một GitHub repository do người dùng chỉ định thành dữ liệu văn bản đơn giản, sẵn sàng cho LLM. Các LLM sẽ sử dụng dữ liệu này làm ngữ cảnh để sinh mã nhằm trả lời truy vấn của người dùng. Cửa sổ ngữ cảnh 200k của MiniMax-M2 khiến nó đặc biệt phù hợp cho việc hiểu các repository lớn.

![](assets/ingest_repository.png)

### 2️⃣ Chỉ số Độ chính xác Mã nguồn (Code Correctness)

Tạo các chỉ số đánh giá bằng G-Eval của Opik. Chỉ số độ chính xác mã nguồn đánh giá chất lượng và tính đúng đắn của mã được sinh ra bằng cách so sánh với mã chuẩn tham chiếu (ground truth).

![](assets/code_correctness.png)

### 3️⃣ Chỉ số Khả năng đọc hiểu Mã nguồn (Code Readability)

Chỉ số này đảm bảo mã nguồn tuân thủ định dạng phù hợp và quy ước đặt tên nhất quán. Nó cũng đánh giá chất lượng của comment và docstring giúp mã nguồn dễ hiểu.

![](assets/code_readability.png)

### 4️⃣ Chỉ số Thực hành tốt nhất (Best Practices)

Chỉ số này đảm bảo mã nguồn có tính mô-đun, hiệu quả và triển khai xử lý lỗi đúng cách.

![](assets/best_practices.png)

### 5️⃣ Sinh phản hồi từ mô hình

Sinh phản hồi bằng các mô hình đã chọn thông qua việc cung cấp codebase đã nạp làm ngữ cảnh. Kết quả được stream song song cho cả hai mô hình, cho phép so sánh trực tiếp cạnh nhau. MiniMax-M2 mang lại tỷ lệ trí tuệ trên chi phí tốt nhất, cho phép triển khai thực tế ở quy mô lớn.

![](assets/generate_model_response.png)

### 6️⃣ Đánh giá mã nguồn đã sinh

Đánh giá các phản hồi được sinh ra bởi các mô hình sử dụng các chỉ số đã nêu ở trên, cung cấp lập luận chi tiết cho từng chỉ số.

![](assets/evaluate_generated_code.png)

### 7️⃣ Giao diện Streamlit

Giao diện Streamlit trực quan giúp đơn giản hóa việc so sánh và đánh giá các mô hình trong một màn hình duy nhất.

![](assets/streamlit_ui.png)

## Hướng dẫn sử dụng nhanh

1. Chọn các mô hình bạn muốn so sánh từ menu thả xuống
2. Nhập URL của một GitHub repository vào thanh bên (sidebar)
3. Nhấn "Ingest Repository" để tải ngữ cảnh của repository
4. Nhập prompt sinh mã của bạn vào khung chat
5. Xem mã nguồn được sinh ra từ cả hai mô hình cạnh nhau
6. Nhấn vào "Evaluate Code" để đánh giá mã bằng Opik
7. Xem các chỉ số đánh giá so sánh hiệu năng của cả hai mô hình

## Các chỉ số đánh giá

Ứng dụng đánh giá mã nguồn được sinh ra bằng ba chỉ số toàn diện được hỗ trợ bởi G-Eval của Opik:

- **Code Correctness**: Đánh giá tính đúng đắn về mặt chức năng của mã được sinh ra

- **Code Readability**: Đo lường mức độ dễ hiểu và dễ bảo trì của mã nguồn

- **Best Practices**: Đánh giá mức độ tuân thủ các tiêu chuẩn lập trình và các phương pháp hay nhất (best practices)

Mỗi chỉ số được chấm theo thang điểm 0–10, với cách diễn giải chung như sau:

- 0–2: Lỗi nghiêm trọng hoặc mã không hoạt động
- 3–5: Triển khai cơ bản với nhiều thiếu sót đáng kể
- 6–8: Triển khai tốt với các vấn đề nhỏ
- 9–10: Triển khai xuất sắc, đáp ứng mọi tiêu chí

Điểm tổng thể được tính bằng trung bình cộng của ba chỉ số này.

## Kết quả thử nghiệm

Dưới đây là một số ví dụ đánh giá so sánh các mô hình khác nhau:

### Truy vấn 1: Xây dựng MCP Server cho GitHub

**Nhiệm vụ**: Xây dựng một MCP server cho phép các AI Agent và chatbot đọc mã nguồn, quản lý issue/PR, phân tích repo và tự động hóa workflow trên GitHub.

**Kết quả** (trên ba chỉ số: Correctness, Readability và Best Practices):
- **MiniMax-M2**: 8.33
- **Kimi-K2**: 9.00

![](assets/test_results_1.png)

### Truy vấn 2: Xây dựng MCP Server cho Notion

**Nhiệm vụ**: MCP Server kết nối tới API của Notion, cho phép AI quản lý ghi chú, danh sách việc cần làm và cơ sở dữ liệu nhằm nâng cao năng suất và khả năng tổ chức.

**Kết quả**:
- **MiniMax-M2**: 8.67
- **Claude Sonnet 4.5**: 8.42

![](assets/test_results_2.png)

### Kết quả đánh giá mở rộng

Dựa trên hơn 10 lượt đánh giá bằng Opik về việc xây dựng các MCP server:

**MiniMax-M2 vs Claude Sonnet 4.5**:
- MiniMax-M2 thắng trong 3 trường hợp
- Claude Sonnet 4.5 thắng trong 7 trường hợp còn lại

![](assets/test_results_3.png)

**MiniMax-M2 vs Kimi-K2**:
- MiniMax-M2 thắng trong 3 trường hợp
- Kimi-K2 thắng trong 7 trường hợp còn lại

![](assets/test_results_4.png)

**Tổng quan**: Tất cả các mô hình đều thể hiện xuất sắc, trong đó Kimi-K2 và Claude Sonnet 4.5 nhỉnh hơn đôi chút trong các bài đánh giá này. Tuy nhiên, MiniMax-M2 mang lại lợi thế đáng kể về hiệu quả chi phí và thông lượng, khiến nó trở nên lý tưởng cho các kịch bản production.

**Điểm nhấn chính**: MiniMax-M2 nhanh gấp đôi và chi phí chỉ bằng 8% so với Claude, thiết lập một tiêu chuẩn hiệu suất mới. Hiện mô hình này đang miễn phí cho các nhà phát triển toàn cầu trong thời gian giới hạn — hãy thử ngay! 🚀

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Data Science khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork repository và gửi pull request với những cải tiến của bạn.
