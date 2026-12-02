# Lộ trình học AI Engineering Hub trên Google Colab & GitHub Codespaces

Tài liệu này phân loại toàn bộ các dự án trong repo theo môi trường chạy tối ưu nhất (miễn phí), kèm checklist để bạn theo dõi tiến độ học tập.

---

## Cách thiết lập nhanh

### 1. Học trên GitHub Codespaces
1. Ở trang chủ repo trên GitHub, bấm nút **Code** → tab **Codespaces** → **Create codespace on main**.
2. File [`.devcontainer/devcontainer.json`](./.devcontainer/devcontainer.json) đã cấu hình sẵn **Python 3.11, Node.js 20, Docker-in-Docker, `uv`** và tự động mở cổng cho Streamlit (`8501`), FastAPI (`8000`), Gradio (`7860`), Frontend (`3000`).
3. Để tránh xung đột thư viện giữa các bài, hãy tạo môi trường ảo riêng cho từng thư mục:
   ```bash
   cd <ten-thu-muc-project>
   uv venv && source .venv/bin/activate
   uv pip install -r requirements.txt
   ```
4. **Mẹo tiết kiệm quota Free (120 core-hours / 15GB storage):** Học xong nhớ bấm **Stop Codespace** (và xóa `.venv` cũ nếu gần đầy ổ đĩa).

### 2. Học trên Google Colab (khi cần GPU T4 miễn phí)
* Mở file `.ipynb` của dự án trực tiếp trên Colab (hoặc clone nhanh bằng `!git clone --depth 1 https://github.com/Ngduonng/ai-engineering-hub.git`).
* Lưu API Key bằng mục **Secrets** (biểu tượng chìa khóa ở thanh trái Colab).

### 3. Kết hợp Codespaces (App/UI) + Colab (Ollama GPU)
* Mở file [`colab_ollama_bridge.ipynb`](./colab_ollama_bridge.ipynb) trên Google Colab (chọn **T4 GPU**) và chạy đủ 4 cell để lấy link công khai (qua Pinggy hoặc ngrok).
* Trong terminal trên Codespaces, chạy `export OLLAMA_HOST="<link-vua-tao>"` (với project dùng thư viện `ollama` hoặc `ollama-python`), hoặc đổi `OLLAMA_BASE_URL` sang link đó (với project dùng LangChain/OpenAI SDK).

---

## Nhóm 1: Học trên Google Colab (Cần GPU / Notebook thuần)

### Fine-tuning, Training, RL & Image Generation (Bắt buộc GPU)
- [ ] [`DeepSeek-finetuning`](./DeepSeek-finetuning)
- [ ] [`grpo-finetuning-qwen3`](./grpo-finetuning-qwen3)
- [ ] [`Build-reasoning-model`](./Build-reasoning-model)
- [ ] [`knowledge distillation`](./knowledge%20distillation)
- [ ] [`train-yolo26-object-detection`](./train-yolo26-object-detection)
- [ ] [`siamese-network`](./siamese-network)
- [ ] [`art_mcp_rl`](./art_mcp_rl)
- [ ] [`imagegen-janus-pro`](./imagegen-janus-pro)

### Notebook thuần (`.ipynb` — mở chạy thẳng trên Colab)
- [ ] [`simple-rag-workflow`](./simple-rag-workflow)
- [ ] [`multi-modal-rag`](./multi-modal-rag)
- [ ] [`eval-and-observability`](./eval-and-observability)
- [ ] [`context-engineering-pipeline`](./context-engineering-pipeline)
- [ ] [`agent2agent-demo`](./agent2agent-demo)
- [ ] [`autogen-stock-analyst`](./autogen-stock-analyst)
- [ ] [`book-writer-flow`](./book-writer-flow)
- [ ] [`content_planner_flow`](./content_planner_flow)

---

## Nhóm 2: Kết hợp Codespaces (UI) + Colab (Ollama GPU)
*(Hoặc chạy hoàn toàn trên Codespaces nếu bạn thay model local bằng API miễn phí như Gemini API / Groq)*

### Local ChatGPT & Thinking UI
- [ ] [`local-chatgpt`](./local-chatgpt)
- [ ] [`local-chatgpt with DeepSeek`](./local-chatgpt%20with%20DeepSeek)
- [ ] [`local-chatgpt with Gemma 3`](./local-chatgpt%20with%20Gemma%203)
- [ ] [`deepseek-thinking-ui`](./deepseek-thinking-ui)
- [ ] [`gpt-oss-thinking-ui`](./gpt-oss-thinking-ui)
- [ ] [`qwen3-thinking-ui`](./qwen3-thinking-ui)
- [ ] [`openai-swarm-ollama`](./openai-swarm-ollama)

### Local OCR & Vision
- [ ] [`gemma3-ocr`](./gemma3-ocr)
- [ ] [`llama-ocr`](./llama-ocr)
- [ ] [`LaTeX-OCR-with-Llama`](./LaTeX-OCR-with-Llama)
- [ ] [`qwen-2.5VL-ocr`](./qwen-2.5VL-ocr)

### RAG & So sánh model dùng Local LLM
- [ ] [`agentic_rag_deepseek`](./agentic_rag_deepseek)
- [ ] [`deepseek-multimodal-RAG`](./deepseek-multimodal-RAG)
- [ ] [`Colivara-deepseek-website-RAG`](./Colivara-deepseek-website-RAG)
- [ ] [`financial-analyst-deepseek`](./financial-analyst-deepseek)
- [ ] [`llama-4-rag`](./llama-4-rag)
- [ ] [`llama-4_vs_deepseek-r1`](./llama-4_vs_deepseek-r1)
- [ ] [`qwen3_vs_deepseek-r1`](./qwen3_vs_deepseek-r1)
- [ ] [`gpt-oss-vs-qwen3`](./gpt-oss-vs-qwen3)
- [ ] [`colbert-rag`](./colbert-rag)
- [ ] [`modernbert-rag`](./modernbert-rag)

---

## Nhóm 3: Học trực tiếp trên GitHub Codespaces (App, MCP, Docker, Node.js, API Cloud)

### MCP (Model Context Protocol) & Server
- [ ] [`pixeltable-mcp`](./pixeltable-mcp) *(Docker)*
- [ ] [`finetune-studio-mcp-app`](./finetune-studio-mcp-app) *(Node.js)*
- [ ] [`agent-with-mcp-memory`](./agent-with-mcp-memory)
- [ ] [`cursor_linkup_mcp`](./cursor_linkup_mcp)
- [ ] [`eyelevel-mcp-rag`](./eyelevel-mcp-rag)
- [ ] [`graphiti-mcp`](./graphiti-mcp)
- [ ] [`kitops-mcp`](./kitops-mcp)
- [ ] [`llamaindex-mcp`](./llamaindex-mcp)
- [ ] [`mcp-agentic-rag`](./mcp-agentic-rag)
- [ ] [`mcp-agentic-rag-firecrawl`](./mcp-agentic-rag-firecrawl)
- [ ] [`mcp-video-rag`](./mcp-video-rag)
- [ ] [`mcp-voice-agent`](./mcp-voice-agent)
- [ ] [`mindsdb-mcp`](./mindsdb-mcp)
- [ ] [`Multi-Agent-deep-researcher-mcp-windows-linux`](./Multi-Agent-deep-researcher-mcp-windows-linux)
- [ ] [`sdv-mcp`](./sdv-mcp)
- [ ] [`stagehand x mcp-use`](./stagehand%20x%20mcp-use)
- [ ] [`ultimate-ai-assitant-using-mcp`](./ultimate-ai-assitant-using-mcp)
- [ ] [`acp-code`](./acp-code)

### Full-stack / Node.js + Python
- [ ] [`amazon-product-analysis-server`](./amazon-product-analysis-server)
- [ ] [`conversational-support-flow`](./conversational-support-flow)
- [ ] [`motia-content-creation`](./motia-content-creation)
- [ ] [`open-agent-builder`](./open-agent-builder)
- [ ] [`stock-portfolio-analysis-agent`](./stock-portfolio-analysis-agent)
- [ ] [`streaming-ai-chatbot`](./streaming-ai-chatbot)

### RAG & Document Pipelines
- [ ] [`agentic_rag`](./agentic_rag)
- [ ] [`corrective-rag`](./corrective-rag)
- [ ] [`deploy-agentic-rag`](./deploy-agentic-rag)
- [ ] [`document-chat-rag`](./document-chat-rag)
- [ ] [`fastest-rag-milvus-groq`](./fastest-rag-milvus-groq)
- [ ] [`fastest-rag-stack`](./fastest-rag-stack)
- [ ] [`github-rag`](./github-rag)
- [ ] [`groundX-doc-pipeline`](./groundX-doc-pipeline)
- [ ] [`multimodal-rag-assemblyai`](./multimodal-rag-assemblyai) *(Docker)*
- [ ] [`notebook-lm-clone`](./notebook-lm-clone)
- [ ] [`rag-sql-router`](./rag-sql-router)
- [ ] [`rag-with-dockling`](./rag-with-dockling)
- [ ] [`trustworthy-rag`](./trustworthy-rag)
- [ ] [`video-rag-gemini`](./video-rag-gemini)
- [ ] [`chat-with-code`](./chat-with-code)

### AI Agents, Crews, Voice & Workflows
- [ ] [`ai_news_generator`](./ai_news_generator)
- [ ] [`ai-avatar-demo`](./ai-avatar-demo)
- [ ] [`ai-podcast-generation`](./ai-podcast-generation)
- [ ] [`ai-podcast-generator`](./ai-podcast-generator)
- [ ] [`audio-analysis-toolkit`](./audio-analysis-toolkit)
- [ ] [`biotech-agentic-analyst`](./biotech-agentic-analyst)
- [ ] [`brand-monitoring`](./brand-monitoring)
- [ ] [`build-code-harness`](./build-code-harness)
- [ ] [`chat-with-audios`](./chat-with-audios)
- [ ] [`context-engineering-workflow`](./context-engineering-workflow)
- [ ] [`database-memory-agent`](./database-memory-agent)
- [ ] [`documentation-writer-flow`](./documentation-writer-flow)
- [ ] [`firecrawl-agent`](./firecrawl-agent)
- [ ] [`flight-booking-crew`](./flight-booking-crew)
- [ ] [`guidelines-vs-traditional-prompt`](./guidelines-vs-traditional-prompt)
- [ ] [`hotel-booking-crew`](./hotel-booking-crew)
- [ ] [`hugging-face-skills`](./hugging-face-skills)
- [ ] [`multilingual-meeting-notes-generator`](./multilingual-meeting-notes-generator)
- [ ] [`multiplatform_deep_researcher`](./multiplatform_deep_researcher)
- [ ] [`omnigraph-multi-agent`](./omnigraph-multi-agent)
- [ ] [`paralegal-agent-crew`](./paralegal-agent-crew)
- [ ] [`parlant-conversational-agent`](./parlant-conversational-agent)
- [ ] [`rag-voice-agent`](./rag-voice-agent)
- [ ] [`real-time-voicebot`](./real-time-voicebot)
- [ ] [`run-jev-inside-agent-harness`](./run-jev-inside-agent-harness)
- [ ] [`sales-analytics-agent`](./sales-analytics-agent)
- [ ] [`web-browsing-agent`](./web-browsing-agent)
- [ ] [`Website-to-API-with-FireCrawl`](./Website-to-API-with-FireCrawl)
- [ ] [`Youtube-trend-analysis`](./Youtube-trend-analysis)
- [ ] [`zep-memory-assistant`](./zep-memory-assistant)
- [ ] [`zep-observations`](./zep-observations)
- [ ] [`openclaw-secure-deployment`](./openclaw-secure-deployment)

### So sánh các Cloud Models (API)
- [ ] [`code-model-comparison`](./code-model-comparison)
- [ ] [`minimaxm2-vs-sonnet4-5-vs-kimik2-vs-gemini3`](./minimaxm2-vs-sonnet4-5-vs-kimik2-vs-gemini3)
- [ ] [`o3-vs-claude-code`](./o3-vs-claude-code)
- [ ] [`sonnet4-vs-o4`](./sonnet4-vs-o4)
- [ ] [`sonnet4-vs-qwen3-coder`](./sonnet4-vs-qwen3-coder)

---

## Tài liệu tham khảo chung
- [`ai-engineering-roadmap`](./ai-engineering-roadmap)
- [`courses`](./courses)
- [`resources`](./resources)
