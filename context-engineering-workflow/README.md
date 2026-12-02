# Context Engineering Pipeline cho Trợ lý Nghiên cứu

Một trợ lý nghiên cứu toàn diện kết hợp nhiều AI Agent sử dụng CrewAI Flows để cung cấp các phản hồi thông minh từ nhiều nguồn cho các truy vấn nghiên cứu.

## Tổng quan kiến trúc

Trợ lý nghiên cứu này sử dụng kiến trúc CrewAI Flow đa tác nhân (multi-agent) với các thành phần sau:

### Các thành phần cốt lõi

1. **Xử lý tài liệu & RAG Pipeline**
   - TensorLake để phân tích cú pháp (parse) tài liệu phức tạp kèm trích xuất có cấu trúc
   - Voyage Context 3 Embeddings giúp hiểu ngữ nghĩa theo ngữ cảnh
   - Milvus Vector Database để tìm kiếm tương đồng (similarity search) hiệu quả
   - Các mô hình OpenAI GPT với định dạng đầu ra có cấu trúc

2. **Lớp bộ nhớ (Memory Layer)**
   - Zep Cloud cho bộ nhớ hội thoại bền vững
   - Theo dõi tùy chọn của người dùng
   - Tóm tắt hội thoại và truy xuất ngữ cảnh

3. **Tích hợp tìm kiếm web**
   - Firecrawl cho khả năng tìm kiếm web theo thời gian thực
   - Truy xuất thông tin mới nhất không có sẵn trong tài liệu

4. **Kiến trúc Flow đa tác nhân**
   - **RAG Agent**: Tìm kiếm xuyên suốt các tài liệu nghiên cứu đã được phân tích
   - **Memory Agent**: Truy xuất lịch sử hội thoại và tùy chọn của người dùng
   - **Web Search Agent**: Tìm kiếm thông tin mới nhất trên web
   - **Tool Calling Agent**: Giao tiếp với các API bên ngoài (có thể mở rộng)
   - **Evaluator Agent**: Lọc và xếp hạng mức độ liên quan của ngữ cảnh
   - **Synthesizer Agent**: Tạo phản hồi cuối cùng mạch lạc

## Quy trình Flow

```mermaid
graph TD
    A["User Query"] --> B["ResearchAssistantFlow<br/>Entry Point"]
    B --> C["Parallel Agent Execution"]
    
    C --> D["RAG Agent<br/>📚 Document Search"]
    C --> E["Memory Agent<br/>🧠 Context Retrieval"]
    C --> F["Web Search Agent<br/>🌐 Real-time Info"]
    C --> G["Tool Calling Agent<br/>🔧 External APIs"]
    
    D --> H["Context Collection<br/>📊 Aggregate Results"]
    E --> H
    F --> H
    G --> H
    
    H --> I["Evaluator Agent<br/>🎯 Filter Relevance"]
    I --> J["Synthesizer Agent<br/>✍️ Generate Response"]
    J --> K["Final Response<br/>📝 Coherent Answer"]
    
    subgraph "RAG Pipeline Components"
        D1["TensorLake<br/>Document Parser"] --> D2["Voyage Context 3<br/>Embeddings"]
        D2 --> D3["Milvus Vector DB<br/>Similarity Search"]
        D3 --> D
    end
    
    subgraph "Memory Components"
        E1["Zep Cloud<br/>Conversation History"] --> E
        E2["User Preferences<br/>Context Summaries"] --> E
    end
    
    subgraph "Generation"
        J1["OpenAI GPT<br/>Structured Output"] --> J
        J2["Citation Management<br/>Confidence Scoring"] --> J
    end
    
    style A fill:#e1f5fe
    style K fill:#e8f5e8
    style I fill:#fff3e0
    style J fill:#f3e5f5
```

## Cấu trúc dự án

```
context-engineering-workflow/
├── 📁 src/                          # Main source code directory
│   ├── 📁 workflows/                # 🎯 Complete workflow orchestration
│   │   ├── 📄 agents.py            # Agent creation from YAML configs
│   │   ├── 📄 tasks.py             # Task creation from YAML configs  
│   │   ├── 📄 flow.py              # Main ResearchAssistantFlow
│   ├── 📁 tools/                   # 🔧 All specialized tools
│   │   ├── 📄 rag_tool.py          # RAG search functionality
│   │   ├── 📄 memory_tool.py       # Memory retrieval tool
│   │   ├── 📄 arxiv_tool.py        # ArXiv academic search
│   │   ├── 📄 web_search_tool.py   # Web search via Firecrawl
│   ├── 📁 rag/                     # 📚 RAG pipeline components
│   │   ├── 📄 rag_pipeline.py      # Unified RAG orchestration
│   │   ├── 📄 retriever.py         # Milvus vector database
│   │   ├── 📄 embeddings.py        # Contextualized embeddings
│   ├── 📁 document_processing/     # 📄 Document parsing & processing
│   │   ├── 📄 doc_parser.py        # TensorLake document parser
│   ├── 📁 memory/                  # 🧠 Memory management
│   │   ├── 📄 memory.py            # Zep memory layer
│   ├── 📁 generation/              # ✍️ Response generation
│   │   ├── 📄 generation.py        # Structured response generation
│   ├── 📁 config/                  # ⚙️ Configuration management
│   │   ├── 📄 config_loader.py     # YAML configuration loader
├── 📁 config/                      # 📋 YAML configuration files
│   ├── 📁 agents/                  # Agent configurations
│   │   └── 📄 research_agents.yaml # Agent roles, goals, backstories
│   └── 📁 tasks/                   # Task configurations  
│       └── 📄 research_tasks.yaml  # Task descriptions, expected outputs
├── 📁 data/                        # 📊 Research documents (PDFs)
├── 📁 outputs/                     # 📤 Generated outputs and results
├── 📄 app.py                       # 🌐 Streamlit web interface
├── 📄 pyproject.toml               # 🔧 Project configuration
├── 📄 uv.lock                      # 🔒 Dependency lock file
└── 📄 README.md                    
```

## Cài đặt & Thiết lập
    
1. **Cài đặt các dependency:**
    Đầu tiên, cài đặt `uv` và thiết lập môi trường:
    ```bash
    # MacOS/Linux
    curl -LsSf https://astral.sh/uv/install.sh | sh

    # Windows
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```

    Cài đặt các dependency:
    ```bash
    # Create a new directory for our project
    uv init research-assistant
    cd research-assistant

    # Create virtual environment and activate it
    uv venv
    source .venv/bin/activate  # MacOS/Linux

    .venv\Scripts\activate     # Windows

    # Install dependencies
    uv sync
    ```

2. **Thiết lập biến môi trường:**
   Tạo tệp `.env` với các API Key của bạn:
   ```env
   TENSORLAKE_API_KEY=your_tensorlake_key
   VOYAGE_API_KEY=your_voyage_key
   OPENAI_API_KEY=your_openai_key
   ZEP_API_KEY=your_zep_key
   FIRECRAWL_API_KEY=your_firecrawl_key
   ```

   Lấy các API Key tại đây:
   - [Tensorlake →](https://tensorlake.ai/)
   - [Zep AI →](https://www.getzep.com/)
   - [Firecrawl →](https://www.firecrawl.dev/)
   - [OpenAI →](https://openai.com)
   - [Voyage →](https://dashboard.voyageai.com/)

4. **Chuẩn bị tài liệu:**
   Đặt các tài liệu nghiên cứu của bạn vào thư mục `data/` (hỗ trợ định dạng PDF)

## Cách sử dụng

```python
uv run app.py or streamlit run app.py
```

## Tính năng nổi bật

### 1. Hỗ trợ trích dẫn mở rộng
Mỗi phản hồi đều bao gồm thông tin ghi nhận nguồn đầy đủ với:

#### 🎯 Tóm tắt mức độ liên quan của nguồn
- **Nguồn liên quan**: Danh sách các nguồn đã sử dụng
- **Điểm liên quan**: Điểm tin cậy (0-1) cho mỗi nguồn
- **Lập luận**: Giải thích lý do lựa chọn nguồn

### 2. Trí tuệ đa nguồn
- Kết hợp tri thức từ tài liệu, bộ nhớ hội thoại, tìm kiếm web và các API bên ngoài
- Mỗi nguồn hoạt động độc lập và song song để tối ưu hiệu suất

### 3. Đánh giá ngữ cảnh thông minh
- Evaluator agent lọc bỏ thông tin không liên quan
- Chỉ những ngữ cảnh phù hợp mới được dùng để sinh phản hồi cuối cùng

### 4. Tổng hợp phản hồi mạch lạc
- Synthesizer agent tạo ra các câu trả lời có cấu trúc rõ ràng
- Trích dẫn nguồn và chấm điểm độ tin cậy hợp lý
- Xử lý khéo léo khi ngữ cảnh không đủ thông tin

### 5. Bộ nhớ bền vững
- Lịch sử hội thoại được lưu trữ trên Zep Cloud
- Tùy chọn người dùng và ngữ cảnh được duy trì xuyên suốt các phiên
- Agentic memory với biểu diễn nội bộ dạng đồ thị (graph-based)

## Yêu cầu API

- **TensorLake**: Phân tích cú pháp tài liệu và trích xuất có cấu trúc
- **Voyage AI**: Embedding theo ngữ cảnh
- **OpenAI**: Sinh phản hồi với đầu ra có cấu trúc
- **Zep Cloud**: Bộ nhớ bền vững và quản lý hội thoại
- **Firecrawl**: Khả năng tìm kiếm web

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, góc nhìn chuyên sâu mới nhất và các tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn. 
