# Trò chuyện với mã nguồn bằng Qwen3-Coder

Nâng cao trải nghiệm làm việc với các kho lưu trữ GitHub thông qua giao diện ngôn ngữ tự nhiên. Chúng tôi phát triển một ứng dụng Streamlit cho phép người dùng tương tác với mã nguồn bằng mô hình Qwen3-Coder. Ứng dụng này mang đến giao diện thân thiện để truy vấn mã nguồn và nhận phản hồi, đi kèm lợi ích bổ sung là xác thực các phản hồi đó bằng Cleanlab Codex.

Chúng tôi sử dụng:

- [Llama_Index](https://docs.llamaindex.ai/en/stable/) để điều phối
- [Milvus](https://milvus.io/) để tự lưu trữ (self-host) một VectorDB
- [Cleanlab](https://help.cleanlab.ai/codex/) codex để xác thực phản hồi
- [OpenRouterAI](https://openrouter.ai/docs/quick-start) để truy cập Qwen3-Coder của Alibaba

## Thiết lập

Thực hiện lần lượt các bước sau:

### Thiết lập Milvus VectorDB

Milvus cung cấp một script cài đặt để chạy dưới dạng Docker container.

Để cài đặt Milvus trong Docker, bạn có thể dùng lệnh sau:

```bash
curl -sfL https://raw.githubusercontent.com/milvus-io/milvus/master/scripts/standalone_embed.sh -o standalone_embed.sh

bash standalone_embed.sh start
```

### Cài đặt các Dependency

```bash
uv sync
```

## Chạy Notebook

Bạn có thể chạy tệp `notebook.ipynb` để kiểm tra chức năng của mã nguồn trong môi trường Jupyter Notebook. Notebook này sẽ hướng dẫn bạn quy trình truy vấn mã nguồn và xác thực các phản hồi.

## Chạy ứng dụng

Để chạy ứng dụng Streamlit, hãy dùng lệnh sau:

```bash
streamlit run app.py
```

Mở trình duyệt và truy cập `http://localhost:8501` để sử dụng ứng dụng.

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, góc nhìn chuyên sâu mới nhất và các tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ này và gửi pull request kèm theo các cải tiến của bạn.
