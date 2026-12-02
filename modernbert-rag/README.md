# Ứng dụng LLama3.2-RAG sử dụng ModernBert

Dự án này tận dụng Llama 3.2 chạy cục bộ để xây dựng một ứng dụng RAG giúp **trò chuyện với tài liệu của bạn**, được hỗ trợ bởi:
- ModernBert cho Embeddings.
- Llama 3.2 cho LLM.
- Streamlit để xây dựng giao diện người dùng (UI).

## Demo

Xem video demo:

![Watch the demo](modernbert-demo.mp4)


## Cài đặt và thiết lập

**Thiết lập Transformers**:

Hiện tại, ModernBERT yêu cầu cài đặt `transformers` từ nhánh chính (ổn định) của kho lưu trữ `transformers`. Sau bản phát hành `transformers` tiếp theo (4.48.x), nó sẽ được hỗ trợ trong gói Python phát hành rộng rãi.

Vì vậy, trước tiên hãy tạo một môi trường ảo mới.
    
```bash
python -m venv modernbert-env
source modernbert-env/bin/activate
```

Sau đó, cài đặt phiên bản `transformers` mới nhất.

```bash
pip install git+https://github.com/huggingface/transformers
```

**Thiết lập Ollama**:
   ```bash
   # setup ollama on linux 
   curl -fsSL https://ollama.com/install.sh | sh
   # pull llama 3.2
   ollama pull llama3.2 
   ```


**Cài đặt các thư viện phụ thuộc (trong môi trường ảo)**:
   Đảm bảo bạn đã cài đặt Python 3.11 trở lên.
   ```bash
   pip install streamlit ollama llama_index-llms-ollama llama_index-embeddings-huggingface
   ```

## Chạy ứng dụng

Cuối cùng, chạy ứng dụng.

```bash
streamlit run rag-modernbert.py
```


---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận miễn phí một cuốn eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request với các cải tiến của bạn.
