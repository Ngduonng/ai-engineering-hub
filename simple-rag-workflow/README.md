# Simple RAG Workflow với LlamaIndex

Hướng dẫn triển khai cơ bản để xây dựng hệ thống Retrieval-Augmented Generation (RAG) sử dụng LlamaIndex.

## Điều kiện tiên quyết

- Python 3.10+
- Ollama

## Cài đặt

1. Cài đặt Ollama:

**macOS**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

**Linux**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

2. Kéo mô hình Llama 2:
```bash
ollama pull llama3.2
```

## Tổng quan dự án

Dự án này minh họa cách:
- Thiết lập một hệ thống RAG cơ bản sử dụng LlamaIndex
- Tích hợp với Ollama để suy luận (inference) LLM cục bộ
- Xử lý và lập chỉ mục tài liệu để truy xuất
- Tạo phản hồi theo ngữ cảnh bằng cách sử dụng tri thức đã lập chỉ mục

## Bắt đầu

1. Clone repository này
2. Làm theo các bước cài đặt ở trên
3. Chạy Jupyter notebook `workflow.ipynb` để xem hệ thống RAG hoạt động

## Lưu ý

Đảm bảo Ollama đang chạy ở chế độ nền trước khi thực thi notebook:
```bash
ollama serve
```
