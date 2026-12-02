# FineTune Studio

FineTune Studio là một ứng dụng MCP (Model Context Protocol) cho phép bạn fine-tune bất kỳ mô hình ngôn ngữ nào trên Hugging Face ngay bên trong Claude mà không cần viết một dòng code nào. Bạn chọn mô hình, chọn bộ dữ liệu (dataset), cấu hình các siêu tham số (hyperparameters), khởi chạy quá trình huấn luyện (training) và trò chuyện với mô hình đã fine-tune, tất cả ngay từ một giao diện được nhúng trong Claude.

![studio.png](./assets/studio.png)

Ở tầng dưới, ứng dụng sử dụng Hugging Face AutoTrain Advanced để thực hiện quá trình huấn luyện trên GPU và tự động khởi tạo một Gradio inference Space riêng tư khi quá trình huấn luyện hoàn tất.

Ứng dụng chạy trên [Manufact](https://manufact.com) (Manufact MCP Cloud), nền tảng triển khai các MCP server và ứng dụng lên môi trường production với khả năng quan sát (observability), nhật ký (logs), chỉ số (metrics) và tích hợp GitHub được xây dựng sẵn.

---

## Tổng quan toàn bộ luồng hoạt động

```
Clone repo
    |
    v
Create HF account and get a write token
    |
    v
Load HF credits (GPU time costs money)
    |
    v
Duplicate the AutoTrain Space into your HF account
    |
    v
Deploy to Manufact (CLI or GitHub auto-deploy)
    |
    v
Set HF_TOKEN on Manufact dashboard
    |
    v
Open Claude, open FineTune Studio, start training
    |
    v
Chat with your fine-tuned model
```

---

## Phần 1: Lấy mã nguồn

### Clone repository

```bash
git clone https://github.com/your-username/finetune-studio-mcp.git
cd finetune-studio-mcp
```

Cài đặt các thư viện phụ thuộc:

```bash
npm install
```

---

## Phần 2: Thiết lập Hugging Face

Bạn cần có một tài khoản Hugging Face, một write token và đủ credit để thanh toán cho thời gian sử dụng GPU.

### Bước 1: Tạo tài khoản Hugging Face

Truy cập [huggingface.co](https://huggingface.co) và đăng ký. Tên người dùng (username) của bạn rất quan trọng vì tất cả các mô hình và Space của bạn sẽ nằm dưới tên đó, ví dụ `yourname/my-fine-tuned-model`.

### Bước 2: Nạp credit

Quá trình fine-tuning chạy trên phần cứng GPU được Hugging Face tính phí theo giờ. Bạn cần nạp sẵn credit trước khi có thể khởi chạy tác vụ huấn luyện.

1. Truy cập [huggingface.co/settings/billing](https://huggingface.co/settings/billing)
2. Trong mục **Credits**, nhấp vào **Buy credits** và mua ít nhất $5 để bắt đầu
3. Credit chỉ bị trừ trong khi tác vụ huấn luyện đang thực sự chạy

Chi phí ước tính cho mỗi lần chạy huấn luyện:

| Phần cứng | Chi phí mỗi giờ | Lần chạy điển hình (mô hình 1B, 3 epochs) |
|---|---|---|
| T4 16GB (tiết kiệm) | ~$0.40/hr | ~45 phút (~$0.30) |
| A10G 24GB small | ~$0.75/hr | ~20 phút (~$0.25) |
| A10G 24GB (mặc định) | ~$1.50/hr | ~15 phút (~$0.38) |
| A100 80GB (mô hình lớn) | ~$4.00/hr | ~10 phút (~$0.67) |

### Bước 3: Tạo Hugging Face token

1. Truy cập [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
2. Nhấp vào **New token**
3. Đặt tên cho token, ví dụ `finetune-studio`
4. Đặt quyền (role) thành **Write** (ứng dụng sẽ thay mặt bạn tạo Space và đẩy mô hình lên)
5. Nhấp vào **Generate token**
6. Sao chép token, chuỗi này bắt đầu bằng `hf_`

Hãy giữ bí mật token này. Bất kỳ ai có nó đều có thể đọc và ghi vào tài khoản HF của bạn.

### Bước 4: Thiết lập AutoTrain Advanced

FineTune Studio sử dụng Hugging Face AutoTrain Advanced để chạy huấn luyện GPU. AutoTrain cần nằm trong tài khoản HF của chính bạn để chi phí được tính trực tiếp cho bạn.

**Nhân bản (Duplicate) Space:**

1. Truy cập [huggingface.co/spaces/autotrain-projects/autotrain-advanced](https://huggingface.co/spaces/autotrain-projects/autotrain-advanced)
2. Nhấp vào menu ba chấm ở góc trên bên phải của thẻ Space và chọn **Duplicate this Space** hoặc nhấn Duplicate nếu hiển thị trên màn hình:

![autotrain-setup.png](./assets/autotrain-setup.png)

3. Đặt owner là tên người dùng của bạn
4. Giữ nguyên tên là `autotrain-advanced`
5. Đặt chế độ hiển thị thành **Private** (quan trọng: Space này sẽ lưu giữ token của bạn)
6. Chọn Hardware: CPU Basic

![autotrain-hardware-selection.png](./assets/hardware.png)

7. Nhấp vào **Duplicate Space**

**Thêm token của bạn làm Space secret:**

![autotrain-secrets.png](./assets/secrets.png)
1. Mở Space của bạn tại `huggingface.co/spaces/yourname/autotrain-advanced`
2. Vào **Settings** (góc trên bên phải)
3. Cuộn xuống mục **Repository secrets**
4. Nhấp vào **New secret**
5. Name: `HF_TOKEN`
6. Value: dán token của bạn từ Bước 3
7. Nhấp vào **Save**

Space sẽ khởi động lại và áp dụng secret. Bạn chỉ cần làm việc này một lần duy nhất.

---

## Phần 3: Triển khai lên Manufact

[Manufact](https://manufact.com) là nền tảng MCP Cloud lưu trữ ứng dụng chạy trong Claude Desktop. Nền tảng này cung cấp cho bạn khả năng triển khai production, URL xem trước (preview URL) cho từng nhánh, nhật ký trực tiếp, chỉ số gọi công cụ (tool-call metrics) và dấu vết JSON-RPC (JSON-RPC traces), tất cả mà không cần viết bất kỳ cấu hình Docker hay YAML nào.

Có hai cách để triển khai: qua CLI (nhanh nhất cho lần triển khai đầu tiên) hoặc tích hợp GitHub (tốt nhất cho quá trình phát triển liên tục với tính năng tự động triển khai mỗi khi push).

---

### Lựa chọn A: Triển khai bằng CLI

Đây là cách nhanh nhất để bắt đầu chạy.

**Cài đặt CLI:**

```bash
npm install -g @mcp-use/cli
```

**Đăng nhập vào Manufact:**

```bash
npx @mcp-use/cli login
```

Lệnh này mở trình duyệt của bạn và đưa bạn qua luồng xác thực của Manufact. Sau khi xác thực, CLI sẽ lưu session token ở máy cục bộ.

**Build và triển khai:**

```bash
npm run build
npx @mcp-use/cli deploy
```

CLI đóng gói server của bạn, tải lên Manufact Cloud và in ra URL trực tiếp khi hoàn tất. Bạn sẽ thấy kết quả tương tự như:

```
Deployed to https://your-server-name.manufact.app/mcp
```

**Thiết lập HF token trên dashboard:**

Sau khi triển khai, truy cập server của bạn trên [manufact.com](https://manufact.com), mở **Settings**, tìm mục **Environment Variables**:

![manufact-env.png](./assets/manufact-env.png)

Tiếp theo, thiết lập biến môi trường `HF_TOKEN`:

![hftoken.png](./assets/hftoken.png)

```
HF_TOKEN = hf_xxxxxxxxxxxxxxxxxxxx
```

Lưu lại và server sẽ khởi động lại với token đã sẵn sàng.

---

### Lựa chọn B: Tự động triển khai qua GitHub (Khuyến nghị cho quá trình phát triển liên tục)

Với cách tiếp cận này, mỗi lần push lên nhánh `main` sẽ tự động triển khai lại server của bạn trên Manufact. Các pull request sẽ có preview URL riêng.

**Bước 1: Đẩy mã nguồn của bạn lên GitHub**

```bash
git remote add origin https://github.com/your-username/finetune-studio-mcp.git
git push -u origin main
```

**Bước 2: Kết nối repository của bạn trên Manufact**

1. Truy cập [manufact.com](https://manufact.com) và đăng nhập
2. Nhấp vào **New Server**
3. Chọn **Import from GitHub** và cấp quyền cho Manufact GitHub App
4. Chọn repository `finetune-studio-mcp` của bạn

Manufact sẽ clone repo của bạn, build và triển khai nó. Từ thời điểm này trở đi, mỗi lần push lên `main` sẽ tự động kích hoạt một bản triển khai mới.

**Bước 3: Thêm HF token của bạn**

Trong server của bạn trên [manufact.com](https://manufact.com):

1. Mở **Settings** sau đó vào **Environment Variables**
2. Thêm một biến mới:
   - Key: `HF_TOKEN`
   - Value: token `hf_xxxxxxxxxxxxxxxxxxxx` của bạn
3. Nhấp vào **Save**

Server sẽ triển khai lại với token đã được thiết lập.

---

## Phần 4: Kết nối với Claude

Khi server của bạn đã hoạt động trên Manufact, bạn cần khai báo nó với Claude.

1. Mở [claude.ai](https://claude.ai) và vào **Settings** rồi chọn **Connectors** (hoặc mục MCP trong workspace của bạn)
2. Thêm một MCP server mới
3. Dán URL server Manufact của bạn, ví dụ `https://your-server-name.manufact.app/mcp`
4. Lưu lại

![claude-setup.png](./assets/claude-connector.png)

Lần tiếp theo khi bạn mở một cuộc hội thoại trong Claude, FineTune Studio sẽ xuất hiện như một công cụ và widget sẽ tải ở bảng điều khiển bên cạnh.

---

## Phần 5: Sử dụng FineTune Studio

Bắt đầu một cuộc trò chuyện mới trong Claude Code và nhập `"start fine-tuning studio"` vào prompt. Thao tác này sẽ tự động mở Finetuning Studio.

Khi widget mở ra trong Claude, bạn sẽ thấy một trình hướng dẫn gồm 4 bước:

```
[1] Select Model  ->  [2] Dataset  ->  [3] Configure  ->  [4] Training
```

Mỗi bước sẽ có dấu tích xanh sau khi hoàn tất.

### Bước 1: Chọn Mô hình

Ứng dụng hiển thị danh sách dạng lưới các mô hình nhỏ phổ biến hoạt động tốt với kỹ thuật fine-tuning LoRA:

- SmolLM2 (135M, 360M, 1.7B)
- Qwen 2.5 (0.5B, 1.5B)
- Gemma 3 1B
- Phi-4 mini

Bạn cũng có thể tìm kiếm bất kỳ mô hình nào trên Hub bằng ô tìm kiếm. Một điểm khởi đầu tốt để thử nghiệm là **SmolLM2-135M-Instruct** vì mô hình này chỉ mất chưa tới 15 phút để huấn luyện trên A10G.

Nhấp vào một thẻ để chọn mô hình, sau đó nhấp **Next**.

### Bước 2: Chọn Bộ dữ liệu (Dataset)

**Từ Hub:** Tìm kiếm bất kỳ bộ dữ liệu công khai nào theo từ khóa. Các bộ dữ liệu fine-tuning phổ biến:

- `tatsu-lab/alpaca` cho tác vụ làm theo chỉ dẫn (instruction following)
- `HuggingFaceH4/ultrachat_200k` cho hội thoại
- `timdettmers/openassistant-guanaco` cho căn chỉnh hội thoại (chat alignment)

**JSONL tùy chỉnh:** Chuyển sang tab **Custom data** và dán trực tiếp các ví dụ của riêng bạn. Mỗi dòng phải là một đối tượng JSON hợp lệ. Định dạng phổ biến nhất là mỗi ví dụ một dòng với trường `text`:

```json
{"text": "### Instruction:\nSummarize this.\n\n### Response:\nHere is the summary."}
```

Ứng dụng sẽ kiểm tra dữ liệu của bạn theo thời gian thực và hiển thị mọi lỗi định dạng trước khi bạn tiếp tục.

Nhấp **Next**.

### Bước 3: Cấu hình Huấn luyện

Tất cả các thiết lập đều có giá trị mặc định hợp lý. Bạn có thể nhấp **Start Training** ngay lập tức hoặc điều chỉnh bất kỳ thông số nào tại đây.

**Loại huấn luyện (Training type):**

| Loại | Khi nào sử dụng |
|---|---|
| SFT (Supervised Fine-Tuning) | Tiêu chuẩn. Tốt nhất cho hầu hết các trường hợp: làm theo chỉ dẫn, thích nghi miền dữ liệu (domain adaptation), học định dạng |
| DPO (Direct Preference Optimization) | Khi bạn có các cặp dữ liệu ưu tiên (phản hồi được chọn vs phản hồi bị từ chối) |
| ORPO (Odds Ratio Preference Optimization) | Giải pháp thay thế cho DPO, thường ổn định hơn |

**Mẫu hội thoại (Chat template):**

| Thiết lập | Sử dụng khi |
|---|---|
| none | Bộ dữ liệu của bạn đã có sẵn trường `text` được định dạng (kiểu alpaca, guanaco, dolly) |
| tokenizer | Bộ dữ liệu của bạn có cột `messages` chứa các dict `{role, content}` |
| llama3 / chatml / alpaca / phi3 | Bạn biết mô hình sử dụng một định dạng template cụ thể |

**Siêu tham số (Hyperparameters):**

| Thiết lập | Mặc định | Tác dụng kiểm soát |
|---|---|---|
| Epochs | 3 | Số lượt duyệt toàn bộ bộ dữ liệu |
| Max Steps | 0 (full run) | Dừng cứng tại N bước, hữu ích cho các bài kiểm tra nhanh |
| Batch Size | 2 | Số lượng ví dụ mỗi bước GPU |
| Learning Rate | 0.0002 | Tốc độ mô hình thích nghi |
| Block Size | 1024 | Độ dài token tối đa cho mỗi ví dụ huấn luyện |
| Gradient Accumulation | 4 | Mô phỏng batch size lớn hơn mà không tốn thêm bộ nhớ |
| Warmup Ratio | 0.1 | Tỷ lệ số bước dùng để khởi động (warmup) learning rate |
| Weight Decay | 0.01 | Điều chuẩn (regularization) để tránh overfitting |

**Thiết lập LoRA** (LoRA chỉ fine-tune một tập nhỏ các tham số được thêm vào thay vì toàn bộ mô hình):

| Thiết lập | Mặc định | Tác dụng kiểm soát |
|---|---|---|
| LoRA Rank (r) | 16 | Kích thước của các ma trận hạng thấp (low-rank). Càng cao = năng lực biểu diễn càng lớn |
| LoRA Alpha | 32 | Hệ số co giãn (scaling factor), thường đặt bằng 2x rank |
| LoRA Dropout | 0.05 | Điều chuẩn trên các lớp LoRA |
| Quantization | none | `int4` hoặc `int8` giúp giảm bộ nhớ nhưng đánh đổi một phần chất lượng |
| Target Modules | all-linear | Các lớp nào sẽ được gắn bộ điều hợp (adapter) LoRA |

**Phần cứng (Hardware):**

| Lựa chọn | GPU | Phù hợp nhất cho |
|---|---|---|
| A10G 24GB (recommended) | NVIDIA A10G | Mô hình lên đến 7B |
| A10G 24GB small | NVIDIA A10G | Mô hình lên đến 3B |
| T4 16GB (budget) | NVIDIA T4 | Mô hình nhỏ, thử nghiệm nhanh |
| A100 80GB | NVIDIA A100 | Mô hình lớn 13B+ |

**Tên dự án (Project name):** Tên được sử dụng cho tác vụ huấn luyện và mô hình được xuất bản. Mô hình của bạn sẽ nằm tại `huggingface.co/yourname/project-name`. Ứng dụng tự động tạo một tên duy nhất.

Nhấp **Start Training**.

### Bước 4: Theo dõi Huấn luyện

Ứng dụng chuyển sang giao diện Training và kiểm tra trạng thái mỗi 10 giây. Bạn sẽ thấy:

- Thanh tiến trình theo dõi tiến độ epoch
- Các chỉ số trực tiếp: loss, learning rate, epoch hiện tại
- Luồng nhật ký (log stream) cuộn liên tục từ container huấn luyện
- Thời gian đã trôi qua ở góc trên bên phải

Khi quá trình huấn luyện kết thúc, bước 4 trên trình hướng dẫn chuyển sang màu xanh lá cây với dấu tích.

### Sau khi Huấn luyện

Màn hình hoàn thành hiển thị ID mô hình của bạn và xác nhận inference Space đã được triển khai:

```
Training complete!

Model ID: yourname/your-project-name
Inference Space deployed, building now (~2-3 min).  View Space ->

[View on Hub]  [Chat with model]  [Redeploy Space]
```

**View on Hub** mở trang mô hình đã fine-tune của bạn trên Hugging Face.

**Chat with model** chuyển sang tab Inference với mô hình của bạn được chọn sẵn. Inference Space cần 2 đến 3 phút để build container và tải các trọng số (weights).

**Redeploy Space** đẩy mã nguồn ứng dụng suy luận mới lên Space. Sử dụng nút này nếu Space trống hoặc không phản hồi.

### Tab Inference

Tab suy luận (inference) là một giao diện trò chuyện đầy đủ. Bạn có thể:

- Trò chuyện với mô hình đã fine-tune của bạn sau khi Space hoạt động
- Chuyển sang bất kỳ mô hình công khai nào khác trên HF bằng cách nhập ID mô hình vào ô nhập mô hình tùy chỉnh
- Điều chỉnh system prompt, temperature và max tokens trong bảng cài đặt (biểu tượng bánh răng, góc trên bên phải)
- Xóa cuộc hội thoại bằng biểu tượng thùng rác

---

## Xử lý sự cố

**"AutoTrain Space not found in your HF account"**

Bạn cần nhân bản (duplicate) AutoTrain Space vào tài khoản của mình trước khi huấn luyện. Xem Phần 2 Bước 4 của hướng dẫn này. Ứng dụng tìm kiếm một Space có tên `autotrain-advanced` dưới tên người dùng của bạn.

**"HF_TOKEN environment variable is not set"**

Server không thể tìm thấy token của bạn. Hãy vào dự án của bạn trên [manufact.com](https://manufact.com), mở Settings, thêm `HF_TOKEN` vào biến môi trường và triển khai lại.

**Huấn luyện bị kẹt ở trạng thái "Initializing" hơn 5 phút**

AutoTrain đang cấp phát GPU container. Ở lần chạy đầu tiên, quá trình này có thể mất 3 đến 5 phút trong khi tải image của container. Nếu vẫn kẹt quá 10 phút, hãy kiểm tra trực tiếp log của Space huấn luyện tại `huggingface.co/spaces/yourname/autotrain-yourprojectname`.

**Inference Space hiển thị trạng thái "building" trong thời gian dài**

Các mô hình lớn (3B+) mất 5 đến 10 phút để tải sau khi container build xong. Bạn có thể theo dõi tiến trình build tại `huggingface.co/spaces/yourname/inference-yourprojectname`.

**Nút "Redeploy Space"**

Nếu inference Space trống hoặc ứng dụng Gradio không phản hồi, hãy nhấp vào **Redeploy Space** trên màn hình hoàn thành huấn luyện. Thao tác này sẽ commit lại mã nguồn ứng dụng suy luận và kích hoạt một bản build mới.

**Mô hình đưa ra phản hồi lộn xộn hoặc lạc đề**

Nguyên nhân phổ biến nhất là sự không khớp giữa chat template được chọn ở Bước 3 và định dạng dữ liệu huấn luyện của bạn. Kiểm tra kỹ xem bạn có đang dùng `none` cho bộ dữ liệu văn bản thuần (plain-text) và `tokenizer` (hoặc một template có tên cụ thể) cho bộ dữ liệu định dạng tin nhắn (message-formatted) hay không.

---

## Chạy cục bộ để phát triển

Để chạy server cục bộ mà không cần triển khai lên Manufact:

```bash
# Install dependencies
npm install

# Build the frontend widget
npm run build

# Set your token and start the server (runs on port 3002)
HF_TOKEN=hf_yourtoken npm start
```

Trỏ MCP client của bạn đến `http://localhost:3002/mcp`.

Để theo dõi các thay đổi ở frontend trong quá trình phát triển:

```bash
npm run dev
```

---

## Cấu trúc dự án

```
server.ts           MCP server. Defines all tools and serves the widget resource.
src/mcp-app.ts      Frontend widget (TypeScript, compiled to a single HTML file).
dist/widget.html    Compiled widget, served by the resource endpoint.
vite.config.ts      Vite build config (single-file output via vite-plugin-singlefile).
.github/workflows/  GitHub Actions workflow for automated Manufact deploys.
```

**Các công cụ MCP được cung cấp bởi server:**

| Công cụ | Chức năng |
|---|---|
| `launch_studio` | Mở widget FineTune Studio trong Claude |
| `search_models` | Tìm kiếm các mô hình nền tảng (base models) trên HF Hub |
| `search_datasets` | Tìm kiếm các bộ dữ liệu trên HF Hub |
| `start_training` | Gửi tác vụ huấn luyện đến AutoTrain |
| `check_training_status` | Kiểm tra tiến độ huấn luyện và triển khai inference Space khi hoàn tất |
| `deploy_inference_space` | Triển khai hoặc triển khai lại thủ công Gradio inference Space |
| `chat_with_model` | Chạy suy luận thông qua Gradio Space đã triển khai |

---

## Ngăn xếp công nghệ (Tech Stack)

| Tầng | Công nghệ |
|---|---|
| MCP server | TypeScript, `@modelcontextprotocol/sdk`, Express |
| Frontend widget | TypeScript, được biên dịch thành một file HTML duy nhất qua Vite |
| Training backend | Hugging Face AutoTrain Advanced |
| Inference backend | Gradio Space với pipeline của `transformers` |
| Deployment | Manufact MCP Cloud (manufact.com) |
| Build and CI | GitHub Actions + `@mcp-use/cli` |

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận miễn phí eBook Data Science** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi đăng ký bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn, kiến thức chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Hãy thoải mái fork repository này và gửi pull request với các cải tiến của bạn.
