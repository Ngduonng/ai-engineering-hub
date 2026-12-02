# Chatbot AI Streaming

Một ví dụ tối giản minh họa **AI streaming theo thời gian thực** và **quản lý trạng thái hội thoại** bằng framework Motia.
![streaming-ai-chatbot](docs/images/streaming-ai-chatbot.gif)

## 🚀 Tính năng

- **AI Streaming theo thời gian thực**: Sinh phản hồi từng token một bằng streaming API của OpenAI
- **Quản lý trạng thái trực tiếp**: Cập nhật trạng thái hội thoại theo thời gian thực cùng lịch sử tin nhắn
- **Kiến trúc hướng sự kiện (Event-driven)**: Luồng API → Event → Streaming Response rõ ràng
- **Độ phức tạp tối thiểu**: Hiệu quả tối đa chỉ với 3 tệp cốt lõi

## 📁 Kiến trúc

```
streaming-ai-chatbot/
├── steps/
│   ├── conversation.stream.ts    # Real-time conversation state
│   ├── chat-api.step.ts         # Simple chat API endpoint  
│   └── ai-response.step.ts      # Streaming AI response handler
├── package.json                 # Dependencies
├── tsconfig.json               # TypeScript configuration
└── README.md                    # This file
```

## 🛠️ Cài đặt

### Cài đặt & Thiết lập

```bash
# Clone the repository
git clone https://github.com/patchy631/ai-engineering-hub.git
cd streaming-ai-chatbot

# Install dependencies
npm install

# Start the development server
npm run dev
```

### Cấu hình OpenAI API
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

**Mở Motia Workbench**:
   Điều hướng đến `http://localhost:3000` để tương tác với chatbot

## 🔧 Hướng dẫn sử dụng

### Gửi tin nhắn trò chuyện

**POST** `/chat`

```json
{
  "message": "Hello, how are you?",
  "conversationId": "optional-conversation-id"  // Optional: If not provided, a new conversation will be created
}
```

**Phản hồi:**
```json
{
  "conversationId": "uuid-v4",
  "message": "Message received, AI is responding...",
  "status": "streaming"
}
```

Phản hồi sẽ được cập nhật khi AI xử lý tin nhắn, với các giá trị trạng thái có thể có:
- `created`: Trạng thái tin nhắn ban đầu
- `streaming`: AI đang tạo phản hồi
- `completed`: Phản hồi đã hoàn tất với toàn bộ nội dung tin nhắn

Khi hoàn tất, phản hồi sẽ chứa tin nhắn AI thực tế thay cho thông báo đang xử lý.

### Cập nhật trạng thái theo thời gian thực

Luồng trạng thái hội thoại cung cấp các bản cập nhật trực tiếp khi AI tạo phản hồi:

- **Tin nhắn người dùng**: Được lưu ngay lập tức với `status: 'completed'`
- **Phản hồi của AI**: Bắt đầu với `status: 'streaming'`, cập nhật theo thời gian thực, kết thúc với `status: 'completed'`

## 🎯 Các khái niệm cốt lõi được minh họa

### 1. **Tích hợp Streaming API**
```typescript
const stream = await openai.chat.completions.create({
  model: 'gpt-4o-mini',
  messages: [...],
  stream: true, // Enable streaming
})

for await (const chunk of stream) {
  // Update state with each token
  await streams.conversation.set(conversationId, messageId, {
    message: fullResponse,
    status: 'streaming',
    // ...
  })
}
```

### 2. **Quản lý trạng thái theo thời gian thực**
```typescript
export const config: StreamConfig = {
  name: 'conversation',
  schema: z.object({
    message: z.string(),
    from: z.enum(['user', 'assistant']),
    status: z.enum(['created', 'streaming', 'completed']),
    timestamp: z.string(),
  }),
  baseConfig: { storageType: 'default' },
}
```

### 3. **Luồng hướng sự kiện (Event-driven Flow)**
```typescript
// API emits event
await emit({
  topic: 'chat-message',
  data: { message, conversationId, assistantMessageId },
})

// Event handler subscribes and processes
export const config: EventConfig = {
  subscribes: ['chat-message'],
  // ...
}
```

## 🌟 Tại sao ví dụ này quan trọng

Ví dụ này thể hiện sức mạnh của Motia chỉ trong **3 tệp**:

- **Streaming dễ dàng**: Phản hồi AI theo thời gian thực với khả năng tự động cập nhật trạng thái
- **Sự kiện an toàn kiểu dữ liệu (Type-safe)**: Đảm bảo an toàn kiểu xuyên suốt từ API đến các trình xử lý sự kiện
- **Quản lý trạng thái tích hợp sẵn**: Không cần đến các thư viện quản lý trạng thái bên ngoài
- **Kiến trúc có khả năng mở rộng**: Thiết kế hướng sự kiện dễ dàng phát triển theo nhu cầu của bạn

Hoàn hảo để minh họa cách Motia giúp các ứng dụng thời gian thực phức tạp trở nên đơn giản và dễ bảo trì.

## 🔑 Biến môi trường

- `OPENAI_API_KEY`: OpenAI API key của bạn (bắt buộc)
- `AZURE_OPENAI_ENDPOINT`: URL Azure OpenAI endpoint của bạn (tùy chọn)
- `AZURE_OPENAI_API_KEY`: Azure OpenAI API key của bạn (tùy chọn)

## 📝 Ghi chú

- Mã tích hợp Azure OpenAI đã được bao gồm nhưng được chú thích (comment) lại cho mục đích demo
- Ví dụ sử dụng mô hình `gpt-4o-mini` để tối ưu chi phí phản hồi
- Toàn bộ dữ liệu hội thoại được lưu trữ trong hệ thống quản lý trạng thái tích hợp sẵn của Motia