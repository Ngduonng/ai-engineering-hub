
# So sánh Claude 3.7 Sonnet và OpenAI o3 sử dụng RAG trên mã nguồn (GitHub).

Dự án này cũng tận dụng [CometML Opik](https://github.com/comet-ml/opik) để xây dựng một pipeline đánh giá và quan sát (observability) đầu-cuối cho ứng dụng RAG.


## Cài đặt và thiết lập

**Lấy API Key**:
   - [Opik API Key](https://www.comet.com/signup)  
   - [Open AI API Key](https://platform.openai.com/api-keys)
   - [Anthropic AI API Key](https://www.anthropic.com/api)

Thêm các khóa này vào tệp `.env` của bạn, tham khảo ```.env.example```



**Cài đặt các thư viện phụ thuộc**:
   Đảm bảo bạn đã cài đặt Python 3.11 trở lên.
   ```bash
   pip install opik llama-index llama-index-agent-openai llama-index-llms-openai llama-index-llms-anthropic --upgrade --quiet
   ```

**Chạy ứng dụng**:

Chạy ứng dụng Streamlit bằng lệnh ``` streamlit run app.py```.

**Chạy đánh giá**:

Bạn có thể chạy mã trong notebook ```Opik for LLM evaluation.ipynb```.

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận miễn phí một cuốn eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request với các cải tiến của bạn.
