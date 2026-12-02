# Máy chủ MCP Phân tích Sản phẩm Amazon

Một máy chủ Model Context Protocol (MCP) sẵn sàng cho môi trường production dùng để phân tích sản phẩm Amazon, **được xây dựng với [mcp-use](https://github.com/mcp-use/mcp-use)** và **vận hành bởi [Bright Data](https://brightdata.com)** cho công cụ Web MCP. Máy chủ này cung cấp một công cụ tương tác cùng widget React đẹp mắt để phân tích sản phẩm Amazon với các thông tin chi tiết toàn diện bao gồm giá cả, tính năng, thông số kỹ thuật, tùy chọn giao hàng và đánh giá của khách hàng.

## 🚀 Được xây dựng với mcp-use

Máy chủ MCP này được vận hành bởi **[mcp-use](https://github.com/mcp-use/mcp-use)**, một framework hiện đại để xây dựng máy chủ MCP với:

- **Tạo máy chủ an toàn kiểu (Type-safe)** - Xây dựng máy chủ MCP với hỗ trợ đầy đủ TypeScript
- **Hỗ trợ widget React** - Tạo các thành phần UI tương tác bằng OpenAI Apps SDK
- **Đơn giản hóa kết nối client** - Dễ dàng kết nối với các máy chủ MCP khác
- **Công cụ phát triển tích hợp sẵn** - Các lệnh hot reload, build và triển khai
- **Không mã nguồn thừa (Zero boilerplate)** - Tập trung vào các công cụ của bạn, không phải hạ tầng

## Tính năng

- 🛒 **Phân tích Sản phẩm Amazon** - Trích xuất dữ liệu sản phẩm toàn diện từ bất kỳ URL Amazon nào
- 🎨 **Widget Tương tác** - Widget React đẹp mắt để hiển thị thông tin chi tiết về sản phẩm
- 📊 **Trích xuất Dữ liệu Phong phú** - Giá cả, tính năng, thông số kỹ thuật, giao hàng, đánh giá và thông tin người bán

## Yêu cầu tiên quyết

- Một tài khoản Bright Data ([đăng ký tại đây](https://brightdata.com))
- Một OpenAI API key ([lấy tại đây](https://platform.openai.com/api-keys))

## Cài đặt

```bash
# Install dependencies
yarn install
# or
npm install
```

## Cấu hình

1. Sao chép tệp mẫu cấu hình môi trường:

```bash
cp .env.example .env
```

2. Thiết lập các biến môi trường bắt buộc sau:

```bash
# Required: Your Bright Data API Key
BRIGHTDATA_API_KEY=your_brightdata_api_key_here

# Required: Your OpenAI API Key
# Get from: https://platform.openai.com/api-keys
OPENAI_API_KEY=your_openai_api_key_here
```

## Phát triển (Development)

[mcp-use](https://github.com/mcp-use/mcp-use) cung cấp các lệnh phát triển tiện lợi:

```bash
# Start development server with hot reload
yarn dev
# or
npm run dev

# Build for production
yarn build
# or
npm run build

# Start production server
yarn start
# or
npm start

# Deploy the server
yarn deploy
# or
npm run deploy
```

Máy chủ phát triển sẽ khởi chạy:

- Máy chủ MCP trên cổng 3000
- Widget được phục vụ tại `/mcp-use/widgets/*`
- Giao diện Inspector UI tại `/inspector`

## Các công cụ khả dụng

### `amazon-product-analysis`

Phân tích bất kỳ URL sản phẩm Amazon nào. Mở một widget tương tác hiển thị thông tin chi tiết toàn diện về sản phẩm.

**Tham số:**

- `url` (bắt buộc): URL sản phẩm Amazon (phải chứa URL đầy đủ hợp lệ của trang sản phẩm)
- `zipcode` (tùy chọn): Mã ZIP để xem giá cả và tùy chọn giao hàng theo vị trí

**Widget:** `amazon-product-analysis` - Hiển thị phân tích sản phẩm tương tác

**Giá trị trả về:** Dữ liệu sản phẩm có cấu trúc bao gồm:

- Thông tin sản phẩm (tiêu đề, hình ảnh, giá, xếp hạng, đánh giá)
- Chi tiết giá cả (giá gốc, mức giảm giá, số tiền tiết kiệm)
- Tính năng sản phẩm
- Thông số kỹ thuật
- Tùy chọn giao hàng
- Thông tin người bán
- Tóm tắt đánh giá của khách hàng
- Thứ hạng theo danh mục

## Các UI Widget

Máy chủ này bao gồm một widget React tùy chỉnh được xây dựng với [mcp-use](https://github.com/mcp-use/mcp-use):

### Phân tích Sản phẩm Amazon (`amazon-product-analysis`)

Một widget tương tác để hiển thị thông tin chi tiết về sản phẩm:

- **Product Card** - Tiêu đề, hình ảnh, giá và xếp hạng sao
- **Image Gallery** - Băng chuyền ảnh có thể thu phóng kèm ảnh thu nhỏ
- **Pricing Deal** - Giá gốc, phần trăm giảm giá, số tiền tiết kiệm
- **Features List** - Các tính năng chính của sản phẩm
- **Delivery Info** - Tùy chọn giao hàng tiêu chuẩn và giao hàng nhanh
- **Seller Info** - Tên người bán, thứ hạng, danh mục
- **Customer Reviews** - Tóm tắt đánh giá và đánh giá nổi bật nhất
- **Product Specs** - Bảng thông số kỹ thuật

Widget được xây dựng với:

- React 19
- Tailwind CSS
- TanStack Query
- Xác thực với Zod
- Các hook của OpenAI Apps SDK

## Kiến trúc

Máy chủ này minh họa sức mạnh của [mcp-use](https://github.com/mcp-use/mcp-use):

- **Phía máy chủ (Server-side)**: Sử dụng [`mcp-use/server`](https://github.com/mcp-use/mcp-use) để tạo công cụ và widget
- **Phía máy khách (Client-side)**: Sử dụng [`mcp-use/react`](https://github.com/mcp-use/mcp-use) cho các hook của widget
- **An toàn kiểu (Type-safe)**: Hỗ trợ đầy đủ TypeScript với các schema Zod
- **Tích hợp Bright Data**: Thu thập dữ liệu sản phẩm Amazon thông qua Bright Data SDK
- **Tích hợp OpenAI**: GPT-4o để trích xuất dữ liệu thông minh

### Luồng dữ liệu

```
User → ChatGPT → MCP Server → amazon-product-analysis tool
                                       ↓
                              Bright Data SDK
                                       ↓
                                 Amazon Website
                                       ↓
                              GPT-4o Data Extraction
                                       ↓
                                Widget Display
                                       ↓
                            Product Insights UI
```

## Cấu trúc dự án

```
amazon-product-analysis-server/
├── index.ts                              # Main server file with API endpoints
├── resources/
│   └── amazon-product-analysis/
│       ├── widget.tsx                    # Main widget component
│       ├── types.ts                      # Zod schemas and TypeScript types
│       ├── server.ts                     # Server-side analysis logic
│       ├── brightdata-tools.ts           # Bright Data integration
│       ├── utils.ts                      # Utility functions (image proxy)
│       ├── hooks/
│       │   └── useProductAnalysis.ts     # React Query hook
│       └── components/
│           ├── ProductCard.tsx           # Product display
│           ├── ImageGallery.tsx          # Image carousel
│           ├── PricingDeal.tsx           # Price info
│           ├── Features.tsx              # Features list
│           ├── DeliveryInfo.tsx          # Shipping options
│           ├── SellerInfo.tsx            # Seller details
│           ├── CustomerReviews.tsx       # Reviews summary
│           └── ProductSpecs.tsx          # Specifications
├── package.json                          # Dependencies
├── tsconfig.json                         # TypeScript configuration
└── README.md                             # This file
```

## Triển khai

### mcp-use Cloud

```bash
# Install the CLI (if not already done)
npm install -g @mcp-use/cli

# Login to mcp-use cloud
npm run mcp-use login

# Deploy your server
npm run mcp-use deploy
```

### Các nền tảng khác

Máy chủ có thể được triển khai lên bất kỳ nền tảng lưu trữ Node.js nào:

- Vercel
- Railway
- Render
- Fly.io
- AWS Lambda (kèm adapter)
- Google Cloud Run

Đảm bảo thiết lập biến môi trường `MCP_URL` thành URL production của bạn.

## Sử dụng trong ChatGPT

1. Triển khai ứng dụng của bạn và lấy URL MCP endpoint (ví dụ: `https://your-app.vercel.app/mcp`)
2. Trong ChatGPT, vào `Apps & Connectors` → `Advanced Settings` và bật chế độ nhà phát triển (developer mode)
3. Tạo Connector:
   - Vào `Apps & Connectors` và nhấp vào `Create`
   - Nhập tên cho connector của bạn
   - Nhập URL máy chủ MCP của bạn
   - Chọn `No Authentication` (hoặc cấu hình xác thực nếu cần)
   - Chấp nhận các điều khoản và điều kiện
   - Nhấp vào `Create`
4. Tạo một cuộc trò chuyện mới và sử dụng lệnh `/` để truy cập connector
5. Thử nhập: "Analyze this Amazon product: https://www.amazon.in/iPhone-Pro-Max-512-Promotion/dp/B0FQG8XCJ1?ref_=ast_sto_dp"

## Xử lý sự cố

### Sản phẩm không được phân tích

- Kiểm tra xem `BRIGHTDATA_API_KEY` của bạn đã được thiết lập chính xác chưa
- Xác minh rằng URL Amazon chứa URL đầy đủ hợp lệ của trang sản phẩm
- Đảm bảo tài khoản Bright Data của bạn vẫn còn tín dụng (credits)
- Kiểm tra console của trình duyệt để xem có lỗi gì không

### Hình ảnh không tải được

- Hình ảnh được proxy qua `/api/image-proxy` để vượt qua CORS
- Kiểm tra xem endpoint image proxy có thể truy cập được hay không

### Widget không hiển thị

- Xác minh máy chủ đang chạy (`npm run dev`)
- Kiểm tra xem widget đã được build chưa (`npm run build`)
- Đảm bảo `widgetMetadata` đã được export
- Kiểm tra console của trình duyệt để xem có lỗi gì không

## Tìm hiểu thêm

- [Tài liệu mcp-use](https://docs.mcp-use.com)
- [Tài liệu Bright Data](https://docs.brightdata.com)
- [OpenAI Apps SDK](https://platform.openai.com/docs/apps)
- [Giao thức MCP](https://modelcontextprotocol.io)

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!

**Nhận ngay một cuốn eBook Khoa học Dữ liệu MIỄN PHÍ** 📖 với hơn 150 bài học thiết yếu về Khoa học Dữ liệu khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các hướng dẫn, phân tích chuyên sâu và tài nguyên độc quyền mới nhất. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork kho lưu trữ và gửi pull request kèm theo các cải tiến của bạn.