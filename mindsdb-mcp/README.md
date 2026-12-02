# 🧠 Unified MCP Server với MindsDB

[![MindsDB](https://img.shields.io/badge/MindsDB-Latest-brightgreen)](https://mindsdb.com/)
[![Docker](https://img.shields.io/badge/docker-required-blue)](https://www.docker.com/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](https://opensource.org/licenses/MIT)

Dự án này xây dựng một unified MCP server để truy vấn và trò chuyện với toàn bộ các nguồn dữ liệu của bạn bằng ngôn ngữ tự nhiên thông qua một giao diện thống nhất được hỗ trợ bởi [MindsDB](https://github.com/mindsdb/mindsdb) và Cursor IDE.

Engine truy vấn liên kết (federated query engine) của MindsDB có thể:
- Hiểu các câu hỏi phức tạp trong ngữ cảnh dữ liệu của tổ chức
- Truy xuất tri thức trên cả các nền tảng dữ liệu có cấu trúc và phi cấu trúc
- Mang lại thông tin chi tiết có giá trị hành động bằng cách chuyển đổi dữ liệu truy xuất được thành các dự đoán và khuyến nghị
- Đảm bảo tính minh bạch trong quá trình suy nghĩ với nhật ký suy luận chi tiết
- Bảo vệ quyền riêng tư dữ liệu bằng cách vận hành trong các môi trường an toàn, riêng tư

## 📚 Mục lục
- [Tổng quan](#-tổng-quan-dự-án)
- [Tính năng](#-tính-năng-chính)
- [Cách hoạt động](#️-cách-hoạt-động)
- [Cài đặt](#️-cài-đặt)
- [Tích hợp nguồn dữ liệu](#-tích-hợp-nguồn-dữ-liệu)
  - [Slack](#-slack)
  - [Gmail](#-gmail)
  - [GitHub](#-github)
  - [Hacker News](#-hacker-news)
- [Tích hợp MCP Server](#-tích-hợp-mcp-server--cursor)
- [Tài nguyên](#-cập-nhật-thông-tin-qua-bản-tin-của-chúng-tôi)
- [Đóng góp](#đóng-góp)

## 🧭 Tổng quan dự án

**Unified MCP Server** là một giải pháp mạnh mẽ cho phép thực hiện các truy vấn liên kết liền mạch trên nhiều nguồn dữ liệu khác nhau thông qua ngôn ngữ tự nhiên. Bằng cách kết hợp khả năng truy vấn liên kết của MindsDB với giao diện của Cursor IDE, người dùng có thể tương tác với dữ liệu của mình bằng các truy vấn hội thoại đơn giản tại một nơi duy nhất.

### 🔑 Tính năng chính
- 🔍 Truy vấn nhiều nguồn dữ liệu chỉ với một prompt duy nhất
- 🧠 Câu trả lời AI nhận biết ngữ cảnh, được điều chỉnh theo dữ liệu đã kết nối của bạn
- 💬 Giao diện trò chuyện thời gian thực bằng Cursor IDE
- 🔧 Thiết kế mô-đun giúp dễ dàng bổ sung thêm các nguồn dữ liệu khác
- 🐳 Triển khai dễ dàng dựa trên Docker

### ⚙️ Cách hoạt động

- Người dùng gửi một truy vấn tới Cursor Agent.
- Client gửi truy vấn của người dùng tới MCP server.
- MCP server gửi truy vấn tới federated query engine.
- Federated query engine tính toán và trả kết quả về cho MCP server.
- MCP server trả kết quả về cho client thông qua host (Cursor).
- AI Agent tổng hợp câu trả lời dựa trên thông tin/kết quả đã truy xuất.
- Người dùng nhận lại câu trả lời được tạo ra.

## 🛠️ Cài đặt

Trước khi cài đặt, hãy đảm bảo bạn đã cài đặt và đang chạy các công cụ sau:
- Docker
- Cursor IDE

### Cài đặt MindsDB
Chạy lệnh này để tạo một Docker container với MindsDB:

```bash
docker run --name mindsdb_container -e MINDSDB_APIS="http,mcp" \
-p 47334:47334 -p 47337:47337 mindsdb/mindsdb
```

Bây giờ bạn có thể truy cập trình soạn thảo MindsDB bằng cách mở `127.0.0.1:47334` trên trình duyệt.

![MindsDB Editor Interface](./assets/mindsdb-editor.png)

### 📦 Thiết lập các gói phụ thuộc

Khởi động Docker container bạn đã tạo ở trên:
```bash
docker start mindsdb_container
```

Mở một shell tương tác bên trong container:
```bash
docker exec -it mindsdb_container sh
```

Trong shell, chạy các lệnh sau để cài đặt các gói phụ thuộc cho các handler của Gmail, Slack và GitHub:
```bash
pip install .[gmail]
pip install .[slack]
pip install .[github]
```

Thoát khỏi shell tương tác:
```bash
exit
```

Khởi động lại container:
```bash
docker restart mindsdb_container
```

## 🔌 Tích hợp nguồn dữ liệu

### 🔗 Slack

#### Thiết lập ứng dụng Slack

1. Truy cập https://api.slack.com/apps và đăng nhập bằng tài khoản Slack của bạn.

2. Tạo một ứng dụng mới chọn `From scratch`.

3. Vào `Basic Information` trong mục `Settings`.

    - Trong mục `App-Level Tokens`, nhấn `Generate Token and Scopes`.

    - Đặt tên token là `socket` và thêm scope `connections:write`.

    - Sao chép và lưu token `xapp-...` — bạn sẽ cần nó để xuất bản chatbot.

4. Vào `Socket Mode` trong mục `Settings` và bật nút chuyển đổi sang `Enable Socket Mode`.

5. Vào `OAuth & Permissions` trong mục `Features`.

   - Thêm các *Bot Token Scopes* sau:

     - `app_mentions:read`
     - `channels:history`
     - `channels:read`
     - `chat:write`
     - `groups:history`
     - `groups:read` *(tùy chọn)*
     - `im:history`
     - `im:read`
     - `im:write`
     - `mpim:read` *(tùy chọn)*
     - `users.profile:read`
     - `users:read` *(tùy chọn)*

   - Trong phần `OAuth Tokens for Your Workspace`, nhấn `Install to Workspace` và sau đó nhấn `Allow`.

   - Sao chép và lưu token `xoxb-...` — bạn sẽ cần nó để xuất bản chatbot.

6. Vào `App Home` trong mục `Features` và tích vào ô `Allow users to send Slash commands and messages from the messages tab`.

7. Vào `Event Subscriptions` trong mục `Features`.

    - Bật nút chuyển đổi sang `Enable Events`.

    - Trong mục `Subscribe to bot events`, nhấn `Add Bot User Event` và thêm `app_mention` và `message.im`.

    - Nhấn `Save Changes`.

8. Bây giờ bạn có thể kết nối ứng dụng của mình với kênh Slack:

    - Đi tới kênh nơi bạn muốn sử dụng bot.

    - Nhấn chuột phải vào kênh và chọn `View Channel Details`.

    - Chọn `Integrations`.
    
    - Nhấn `Add an App`.

#### Tạo Database

Sau khi hoàn tất các bước trên, bạn có thể sử dụng các token đã tạo từ bước 3 và bước 5 để khởi tạo Slack handler trong MindsDB.

Để kết nối các nguồn dữ liệu của bạn với MindsDB, hãy mở trình soạn thảo MindsDB đang chạy cục bộ tại `127.0.0.1:47334` và chạy lệnh sau để tích hợp Slack:
```SQL
CREATE DATABASE mindsdb_slack
WITH ENGINE = 'slack',
PARAMETERS = {
  "token": "xoxb-...",
  "app_token": "xapp-..."
};
```

### 📧 Gmail

#### Thiết lập Gmail API

1. Tạo một Google Cloud Platform (GCP) Project:

    - Truy cập [GCP Console](https://console.cloud.google.com/).

    - Tạo một dự án mới.

    - Đặt tên cho dự án mới của bạn.

    - Nhấn `Create` để tạo dự án mới.

2. Bật Gmail API:

    - Trong GCP Console, chọn dự án của bạn.

    - Điều hướng tới `APIs & Services` > `Library`.

    - Trong thanh tìm kiếm, tìm `Gmail`.

    - Nhấn vào `Gmail API`, sau đó nhấn `Enable`.

3. Tạo thông tin xác thực (credentials) cho Gmail API:

    - Điều hướng tới `APIs & Services` > `Credentials`.

    - Nhấn vào nút `Create Credentials` và chọn `OAuth client ID`.

    - Nếu bạn chưa cấu hình màn hình đồng ý OAuth (OAuth consent screen) trước đây, bạn sẽ được yêu cầu cấu hình ngay bây giờ. 
    Đảm bảo chọn `External` cho `User Type` và chọn các scope cần thiết. 
    Đảm bảo lưu lại các thay đổi.

    - Bây giờ, tạo OAuth client ID. Chọn `Web application` cho `Application Type` và đặt tên cho nó.

    - Thêm URL MindsDB sau vào `Authorized redirect URIs`:

        - Đối với cài đặt cục bộ, thêm http://localhost/verify-auth
        - Đối với Cloud, thêm http://cloud.mindsdb.com/verify-auth.
    
    - Nhấn `Create`.

4. Tải xuống tệp JSON:

    - Sau khi tạo credentials, nhấn nút tải xuống (biểu tượng mũi tên chỉ xuống) ở phía bên phải client ID của bạn. Thao tác này sẽ tải xuống một tệp JSON; bạn sẽ dùng đường dẫn tới tệp đó trong tham số `credentials_file`.

5. Thêm xác thực người dùng:

    - Điều hướng tới `APIs & Services` > `OAuth consent screen` > `Audience`.

    - Trong mục `Test users`, thêm tài khoản Google của bạn và lưu lại.

#### Tạo Database

Mở trình soạn thảo MindsDB đang chạy cục bộ tại `127.0.0.1:47334` và chạy lệnh sau để tích hợp Gmail:
```SQL
CREATE DATABASE mindsdb_gmail
WITH ENGINE = 'gmail',
PARAMETERS = {
  "credentials_file": "path/to/credentials.json",
  "scopes": ['https://.../gmail.compose', 'https://.../gmail.readonly']
};
```

Khi được nhắc, hãy đăng nhập bằng tài khoản Google bạn đã thêm vào `Test users` trong ứng dụng của mình là bạn đã sẵn sàng.

### 🐙 GitHub

#### Tạo API key

1. Trong hồ sơ GitHub của bạn, vào `Settings`.

2. Ở thanh bên trái, nhấn `<> Developer settings`.

3. Ở thanh bên trái, trong mục `Personal access tokens`, nhấn `Fine-grained tokens`.

4. Nhấn `Generate new token`.

5. Trong mục `Token name`, nhập tên cho token.

6. Nhấn `Generate token`.

#### Tạo Database

Mở trình soạn thảo MindsDB đang chạy cục bộ tại `127.0.0.1:47334` và chạy lệnh sau để tích hợp GitHub:
```SQL
CREATE DATABASE mindsdb_github
WITH ENGINE = 'github',
PARAMETERS = {
  "repository": "username/repo",
  "api_key": <YOUR_PERSONAL_ACCESS_TOKEN>
};
```

### 🚀 Hacker News

Không cần xác thực đối với Hacker News.

#### Tạo Database

Mở trình soạn thảo MindsDB đang chạy cục bộ tại `127.0.0.1:47334` và chạy lệnh sau để tích hợp Hacker News:
```SQL
CREATE DATABASE mindsdb_hackernews
WITH ENGINE = 'hackernews';
```

## 🧠 Tích hợp MCP Server + Cursor

Thực hiện các bước sau để tích hợp MindsDB MCP server với Cursor:

1. Mở Cursor và đi tới: `File` → `Preferences` → `Cursor Settings` → `MCP` → `Add new global MCP server`

![Add MCP Server in Cursor](./assets/cursor-mcp-settings.png)

2. Trong tệp `mcp.json`, thêm nội dung sau:
```json
{
    "mcpServers": {
        "mindsdb": {
            "url": "http://127.0.0.1:47337/sse"
        } 
    }
}
```

3. Đảm bảo rằng MindsDB được liệt kê như một MCP server và bật nút chuyển đổi để kết nối server với host.

![MindsDB MCP Server Listed](./assets/mindsdb-mcp-listed.png)

Sau khi hoàn thành tất cả các bước trên, bây giờ chúng ta đã sẵn sàng trò chuyện với dữ liệu của mình thông qua unified MindsDB MCP server.

Mở cửa sổ chat của Cursor và chọn chế độ Agent từ menu thả xuống.

![Cursor Chat Agent Mode](./assets/cursor-chat-agent.png)

Đặt câu hỏi trên dữ liệu của bạn.

{chat screenshot images}

---

## 📬 Cập nhật thông tin qua Bản tin của chúng tôi!
**Nhận MIỄN PHÍ eBook Khoa học Dữ liệu** 📖 với hơn 150 bài học thiết yếu về Data Science khi bạn đăng ký nhận bản tin của chúng tôi! Luôn cập nhật các bài hướng dẫn mới nhất, góc nhìn chuyên sâu và tài nguyên độc quyền. [Đăng ký ngay!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Đóng góp

Chúng tôi luôn hoan nghênh mọi đóng góp! Vui lòng fork repository và gửi pull request với những cải tiến của bạn.

