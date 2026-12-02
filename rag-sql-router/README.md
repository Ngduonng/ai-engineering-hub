# RAG với SQL Router

Chúng tôi đang phát triển một hệ thống hướng dẫn bạn tạo một agent tùy chỉnh. Agent này có thể truy vấn chỉ mục Vector Database của bạn để truy xuất dựa trên RAG hoặc truy vấn một engine SQL riêng biệt.

## 🔍 **Thành phần quan trọng: Xác thực phản hồi (Response Validation)**

**Trong khi mọi người đều cố gắng xây dựng các agent, không ai chỉ cho bạn cách đảm bảo đầu ra của chúng đáng tin cậy.**

**[Cleanlab Codex](https://help.cleanlab.ai/codex/)**, được phát triển bởi các nhà nghiên cứu từ MIT, cung cấp một nền tảng để đánh giá và giám sát bất kỳ ứng dụng RAG hoặc agentic nào bạn đang xây dựng. Hệ thống này tích hợp Cleanlab Codex để tự động xác thực phản hồi, đảm bảo đầu ra AI của bạn đáng tin cậy và liên tục được cải thiện.

### **Tại sao Cleanlab Codex lại thiết yếu:**

- **🔍 Phát hiện tự động**: Tự động phát hiện các phản hồi không chính xác/không hữu ích từ AI của bạn
- **📈 Cải tiến liên tục**: Cho phép các Chuyên gia Lĩnh vực (SME) trực tiếp cải thiện phản hồi mà không cần sự can thiệp của đội ngũ kỹ thuật
- **🎯 Chấm điểm độ tin cậy**: Cung cấp các chỉ số độ tin cậy cho mọi phản hồi
- **🔄 Xác thực thời gian thực**: Xác thực truy vấn và phản hồi theo thời gian thực
- **📊 Phân tích**: Theo dõi tỷ lệ cải thiện và chất lượng phản hồi theo thời gian

### **Cách hoạt động trong hệ thống này:**

1. **Xử lý truy vấn**: Các truy vấn của bạn được Cleanlab Codex tự động xác thực
2. **Xác thực phản hồi**: Phản hồi của AI được chấm điểm về độ tin cậy và độ chính xác
3. **Can thiệp của SME**: Các Chuyên gia Lĩnh vực có thể cải thiện phản hồi thông qua giao diện Codex
4. **Học tập liên tục**: Hệ thống học hỏi từ các phản hồi đã được xác thực cho các truy vấn trong tương lai

Chúng tôi sử dụng:

- [Llama_Index](https://docs.llamaindex.ai/en/stable/) để điều phối
- [Docling](https://docling-project.github.io/docling) để đơn giản hóa việc xử lý tài liệu
- [Milvus](https://milvus.io/) để tự lưu trữ (self-host) một Vector Database
- **[Cleanlab Codex](https://help.cleanlab.ai/codex/)** để **xác thực phản hồi và đảm bảo độ tin cậy** ⭐
- [OpenRouterAI](https://openrouter.ai/docs/quick-start) để truy cập mô hình Qwen của Alibaba

> **💡 Điểm cốt lõi**: Trong khi hầu hết các bài hướng dẫn chỉ tập trung vào việc xây dựng agent, **[Cleanlab Codex](https://help.cleanlab.ai/codex/)** giải quyết khoảng trống quan trọng là đảm bảo các agent đó tạo ra đầu ra đáng tin cậy và chuẩn xác.

## Thiết lập

Thực hiện lần lượt từng bước sau:

### Thiết lập Milvus VectorDB

Milvus cung cấp một script cài đặt để chạy nó dưới dạng Docker container.

Để cài đặt Milvus trong Docker, bạn có thể sử dụng lệnh sau:

```bash
curl -sfL https://raw.githubusercontent.com/milvus-io/milvus/master/scripts/standalone_embed.sh -o standalone_embed.sh

bash standalone_embed.sh start
```

### Cài đặt các thư viện phụ thuộc

```bash
uv sync
```

## Chạy Notebook

Bạn có thể chạy tệp `notebook.ipynb` để kiểm thử chức năng của mã nguồn trong môi trường Jupyter Notebook. Notebook này sẽ giúp bạn hiểu về định tuyến (routing), gọi công cụ (tool calling) và xác thực phản hồi.

## Chạy ứng dụng

Để chạy ứng dụng Streamlit, sử dụng lệnh sau:

```bash
streamlit run app.py
```

Mở trình duyệt của bạn và truy cập `http://localhost:8501` để sử dụng ứng dụng.

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Hãy thoải mái fork repository này và gửi pull request với các cải tiến của bạn.
