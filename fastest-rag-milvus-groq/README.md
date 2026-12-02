
# Hệ thống RAG nhanh nhất với Milvus và Groq

Dự án này xây dựng ngăn xếp công nghệ (stack) nhanh nhất để tạo ứng dụng RAG với **độ trễ truy xuất < 15ms**. 

Hệ thống tận dụng lượng tử hóa nhị phân (binary quantization) để truy xuất hiệu quả kết hợp với tốc độ suy luận siêu nhanh của Groq.

Chúng ta sử dụng:

- LlamaIndex để điều phối ứng dụng RAG.
- Milvus vectorDB để lập chỉ mục (indexing) và lưu trữ vector nhị phân.
- Groq làm công cụ suy luận (inference engine) cho Kimi K2 của MoonshotAI.
- [Beam](https://www.beam.cloud/) để triển khai serverless siêu nhanh.

## Thiết lập và Cài đặt

Đảm bảo bạn đã cài đặt Python 3.11 trở lên trên hệ thống.

Trước tiên, hãy cài đặt `uv` và thiết lập dự án cùng môi trường Python của chúng ta:
```bash
# MacOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Cài đặt thư viện phụ thuộc**:

```bash
# Create a new directory for our project
uv init fastest-rag
cd fastest-rag

# Create virtual environment and activate it
uv venv
source .venv/bin/activate  # MacOS/Linux

.venv\Scripts\activate     # Windows

# Install dependencies
uv add pymilvus llama-index llama-index-embeddings-huggingface llama-index-llms-groq streamlit beam-client
```

**Thiết lập Groq**:

Lấy API key từ [Groq](https://console.groq.com/) và thiết lập vào file `.env` như sau:

```bash
GROQ_API_KEY=<YOUR_GROQ_API_KEY> 
```

**Thiết lập Beam**:

- Truy cập https://www.beam.cloud/ và bắt đầu
- Token mặc định của bạn sẽ được tạo tự động

Trong terminal của bạn, chạy lệnh kèm beam token để đăng ký:
```bash
beam configure default --token <YOUR_BEAM_TOKEN>
```

**Triển khai ứng dụng lên Beam cloud**:
```bash
python start_server.py
```

Lệnh này sẽ triển khai thành công ứng dụng Streamlit của bạn lên Beam cloud. 

Sao chép đường dẫn được tạo ra và truy cập ứng dụng trực tiếp từ trình duyệt của bạn.

**Chạy ứng dụng cục bộ (tùy chọn)**:

   Hoặc bạn cũng có thể chạy ứng dụng cục bộ bằng lệnh sau:

   ```bash
   streamlit run app.py
   ```

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận miễn phí eBook Data Science** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi đăng ký bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, kiến thức chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork repository và gửi pull request với các cải tiến của bạn. 
