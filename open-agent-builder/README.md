# Open Agent Builder (với Composio)

> **Lưu ý:** Dự án này thực chất là một bản fork của [Open Agent Builder](https://github.com/firecrawl/open-agent-builder) do nhóm [Firecrawl](https://firecrawl.dev) phát hành. Một số tính năng vẫn còn rất mới và chúng tôi hoan nghênh mọi đóng góp cũng như PR!

Ứng dụng này là một trình tạo Workflow trực quan để xây dựng các pipeline AI Agent được hỗ trợ bởi tích hợp hơn 10.000 công cụ của [Composio](https://composio.dev/), tạo nên một lớp kỹ năng (skill layer) cho các AI Agent của bạn. Về cơ bản, bạn xây dựng các Workflow agent phức tạp bằng giao diện kéo-thả, sau đó thực thi chúng với các bản cập nhật streaming theo thời gian thực.

Cách thức hoạt động:

1. **Giao diện kéo-thả** để xây dựng các Workflow agent
2. **Thực thi theo thời gian thực** với các bản cập nhật streaming
3. **8 loại node cốt lõi**: Start, Agent, Tools, Transform, If/Else, While Loop, User Approval, End
4. **Hỗ trợ giao thức MCP** để tích hợp công cụ có khả năng mở rộng bằng Composio

Chúng tôi sử dụng:

| Công nghệ                                                  | Mục đích                                                                                                |
| ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| **[Composio](https://composio.dev)**                       | Tích hợp hơn 10.000 công cụ tạo thành lớp kỹ năng cho các AI Agent của bạn                              |
| **[Next.js 16 (canary)](https://nextjs.org/)**             | Framework React với App Router cho frontend và các API route                                            |
| **[TypeScript](https://www.typescriptlang.org/)**          | Phát triển an toàn kiểu (type-safe) trên toàn bộ stack                                                  |
| **[LangGraph](https://github.com/langchain-ai/langgraph)** | Công cụ điều phối Workflow với quản lý trạng thái, định tuyến có điều kiện và hỗ trợ human-in-the-loop |
| **[Convex](https://convex.dev)**                           | Cơ sở dữ liệu thời gian thực với khả năng phản ứng tự động cho các Workflow, lượt thực thi và dữ liệu người dùng |
| **[Clerk](https://clerk.com)**                             | Xác thực và quản lý người dùng với tích hợp JWT                                                         |
| **[Tailwind CSS](https://tailwindcss.com/)**               | Framework CSS utility-first cho giao diện đáp ứng (responsive UI)                                       |
| **[React Flow](https://reactflow.dev/)**                   | Khung vẽ tạo Workflow trực quan với các node kéo-thả                                                    |
| **[Anthropic](https://www.anthropic.com/)**                | Tích hợp Claude AI với hỗ trợ MCP gốc (Claude Haiku 4.5 & Sonnet 4.5)                                  |
| **[OpenAI](https://platform.openai.com/)**                 | Tích hợp gpt-5                                                                                          |
| **[Groq](https://groq.com/)**                              | Suy luận (inference) nhanh cho các mô hình mở                                                           |
| **[E2B](https://e2b.dev)**                                 | Thực thi mã trong môi trường sandbox cho các node transform bảo mật                                     |

## Cài đặt & Thiết lập

### 1. Clone kho lưu trữ

```bash
git clone https://github.com/patchy631/ai-engineering-hub.git
cd ai-engineering-hub/open-agent-builder
npm install
```

### 2. Thiết lập Convex (Cơ sở dữ liệu)

Convex xử lý toàn bộ việc lưu trữ dữ liệu Workflow và quá trình thực thi.

```bash
# Install Convex CLI globally
npm install -g convex

# Initialize Convex project
npx convex dev
```

Thao tác này sẽ:

- Mở trình duyệt của bạn để tạo/liên kết một dự án Convex
- Tạo biến `NEXT_PUBLIC_CONVEX_URL` trong tệp `.env.local` của bạn
- Khởi động máy chủ phát triển Convex

Hãy giữ máy chủ phát triển Convex tiếp tục chạy trong một terminal riêng.

### 3. Thiết lập Clerk (Xác thực)

Clerk cung cấp tính năng xác thực và quản lý người dùng bảo mật.

1. Truy cập [clerk.com](https://clerk.com) và tạo một ứng dụng mới
2. Trong bảng điều khiển Clerk của bạn:
   - Đi tới **API Keys**
   - Sao chép các khóa của bạn
3. Đi tới **JWT Templates** → **Convex**:
   - Nhấp vào "Apply"
   - Sao chép issuer URL

Thêm vào tệp `.env.local` của bạn:

```bash
# Clerk Authentication
NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=pk_test_...
CLERK_SECRET_KEY=sk_test_...

# Clerk + Convex Integration
CLERK_JWT_ISSUER_DOMAIN=https://your-clerk-domain.clerk.accounts.dev
```

### 4. Cấu hình Xác thực Convex

Chỉnh sửa `convex/auth.config.ts` và cập nhật tên miền:

```typescript
export default {
  providers: [
    {
      domain: "https://your-clerk-domain.clerk.accounts.dev", // Your Clerk issuer URL
      applicationID: "convex",
    },
  ],
};
```

Sau đó đẩy cấu hình xác thực lên Convex:

```bash
npx convex dev
```

### 5. Tùy chọn: Cấu hình Nhà cung cấp LLM Mặc định

Mặc dù người dùng có thể thêm các LLM API Key của riêng mình thông qua giao diện người dùng (Settings → API Keys), bạn vẫn có thể tùy chọn thiết lập nhà cung cấp mặc định trong `.env.local`:

```bash
# Anthropic Claude (Recommended - Native MCP support with Haiku 4.5 & Sonnet 4.5)
ANTHROPIC_API_KEY=sk-ant-...

# OpenAI GPT-5
OPENAI_API_KEY=sk-...

# Groq
GROQ_API_KEY=gsk_...
```

> **Quan trọng:** Đối với các Workflow sử dụng công cụ MCP, Anthropic Claude hiện là nhà cung cấp được khuyến nghị vì có hỗ trợ MCP gốc.

### 6. Tùy chọn: Trình thông dịch mã E2B

Đối với các node transform nâng cao có thực thi mã trong sandbox:

```bash
# E2B Code Interpreter (Optional)
E2B_API_KEY=e2b_...
```

Lấy khóa của bạn tại [e2b.dev](https://e2b.dev)

## Chạy ứng dụng

```bash
# Terminal 1: Convex dev server
npx convex dev

# Terminal 2: Next.js dev server
npm run dev
```

Hoặc chạy cả hai bằng một lệnh:

```bash
npm run dev:all
```

Truy cập [http://localhost:3000](http://localhost:3000)

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận miễn phí một cuốn eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, kiến thức chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng fork kho lưu trữ này và gửi pull request với các cải tiến của bạn.
