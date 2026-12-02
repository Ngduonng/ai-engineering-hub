# OpenClaw trên DigitalOcean: Hướng dẫn Triển khai Bảo mật

Tài liệu tham khảo từng bước để triển khai OpenClaw một cách bảo mật trên DigitalOcean Droplet với Tailscale, tăng cường bảo mật SSH và cấu hình tường lửa.

Hướng dẫn đi kèm video YouTube: [SẮP RA MẮT]

---

## 1. Triển khai Droplet

Truy cập [DigitalOcean Marketplace](https://do.co/4swLlx2) và triển khai OpenClaw 1-Click Droplet.

Cấu hình khuyến nghị: **4 GB RAM / 2 vCPU** (`s-2vcpu-4gb`)

Sử dụng xác thực bằng **SSH Key** (không dùng mật khẩu).

> Bảng điều khiển có thể hiển thị trạng thái "ready" trước khi SSH sẵn sàng. Hãy đợi khoảng 60 giây trước khi kết nối.

---

## 2. Kết nối SSH và Cấu hình OpenClaw

Kết nối tới Droplet của bạn:

```bash
ssh root@your-droplet-ip
```

Trình thiết lập tương tác sẽ hỏi nhà cung cấp LLM của bạn (Anthropic, OpenAI hoặc Gradient) và API Key. Làm theo các lời nhắc để ghép nối với Gateway Dashboard.

Xác minh OpenClaw đang chạy bằng cách khởi chạy Terminal UI:

```bash
/opt/openclaw-tui.sh
```

---

## 3. Kết nối Telegram

Trong Telegram, nhắn tin cho **@BotFather** và nhập `/newbot` để tạo một bot. Sao chép **bot token**.

Trên Droplet, thêm Telegram làm một kênh (channel):

```bash
/opt/openclaw-cli.sh channels add
```

Chọn Telegram và dán bot token của bạn.

Mở liên kết sâu (deep link) mà BotFather đã cung cấp cho bạn và gửi một tin nhắn. Sao chép **Telegram user ID** của bạn từ phản hồi, sau đó thêm nó vào **allow list** trong OpenClaw Gateway Dashboard.

---

## 4. Cài đặt và Cấu hình Tailscale

Cài đặt Tailscale trên Droplet:

```bash
curl -fsSL https://tailscale.com/install.sh | sh
```

Khởi chạy với hỗ trợ SSH:

```bash
tailscale up --ssh
```

Xác thực qua liên kết được cung cấp, sau đó kiểm tra lại:

```bash
tailscale status
```

Ghi lại địa chỉ IP Tailscale của bạn (ví dụ: `100.x.x.x`). Bạn sẽ cần nó cho các bước tiếp theo.

Cài đặt Tailscale trên máy cục bộ của bạn và đăng nhập bằng cùng một tài khoản.

---

## 5. Tăng cường bảo mật SSH

Chỉnh sửa cấu hình SSH:

```bash
sudo nano /etc/ssh/sshd_config
```

Thêm hoặc cập nhật các dòng sau:

```
ListenAddress 100.x.x.x
PasswordAuthentication no
PermitRootLogin no
```

Thay `100.x.x.x` bằng địa chỉ IP Tailscale thực tế của bạn.

Tác dụng của từng thiết lập:
- **ListenAddress**: SSH chỉ chấp nhận kết nối từ giao diện mạng Tailscale. Các kết nối từ internet công cộng sẽ bị từ chối.
- **PasswordAuthentication no**: Bắt buộc chỉ sử dụng xác thực bằng khóa (key-based authentication).
- **PermitRootLogin no**: Chặn mọi nỗ lực đăng nhập bằng quyền root.

Kiểm tra các tệp ghi đè của nhà cung cấp đám mây có thể hoàn tác các thiết lập này:

```bash
ls /etc/ssh/sshd_config.d/
```

Nếu tệp `50-cloud-init.conf` tồn tại, hãy chỉnh sửa nó:

```bash
sudo nano /etc/ssh/sshd_config.d/50-cloud-init.conf
```

Đảm bảo tệp chứa dòng sau:

```
PasswordAuthentication no
```

---

## 6. Tạo Người dùng không có quyền Root

Tạo một người dùng mới:

```bash
adduser akshay
```

Cấp quyền sudo:

```bash
usermod -aG sudo akshay
```

Xác minh:

```bash
su - akshay
sudo whoami
```

Nếu đầu ra là `root`, người dùng đã có quyền sudo nhưng mặc định không chạy dưới quyền root.

---

## 7. Áp dụng Thay đổi và Kiểm tra

Khởi động lại SSH để áp dụng tất cả các thay đổi:

```bash
sudo systemctl restart ssh
```

Từ thời điểm này, SSH chỉ hoạt động thông qua Tailscale. Kiểm tra từ máy cục bộ của bạn:

```bash
ssh akshay@your-tailscale-ip
```

Truy cập Terminal UI bằng người dùng mới:

```bash
sudo /opt/openclaw-tui.sh
```

---

## 8. Cấu hình Tường lửa DigitalOcean

Trong bảng điều khiển DigitalOcean, đi tới **Networking**, sau đó chọn **Firewalls** và tạo một tường lửa mới.

Thêm một quy tắc chiều vào (inbound rule) duy nhất:

| Trường | Giá trị |
|---|---|
| Type | Custom |
| Protocol | UDP |
| Port | 41641 |
| Sources | All IPv4, All IPv6 (`::/0`) |

Quy tắc này chỉ cho phép đường hầm WireGuard của Tailscale. Mọi lưu lượng truy cập chiều vào khác đều bị chặn.

Gắn tường lửa vào Droplet của bạn.

---

## 9. Truy cập Gateway Dashboard

Trên **máy cục bộ** của bạn, sử dụng chuyển tiếp cổng SSH (SSH port forwarding):

```bash
ssh -N -L 18789:127.0.0.1:18789 akshay@your-tailscale-ip
```

Sau đó mở `http://localhost:18789` trong trình duyệt của bạn.

Cách này hoạt động vì kết nối SSH chạy qua đường hầm Tailscale (UDP 41641). Cổng 18789 không bao giờ bị lộ ra internet công cộng.

---

## 10. Thiết lập Chính sách Thực thi

SSH vào Droplet của bạn và chạy:

```bash
sudo /opt/openclaw-cli.sh config set tools.exec.host gateway
sudo /opt/openclaw-cli.sh config set tools.exec.ask off
sudo /opt/openclaw-cli.sh config set tools.exec.security full
```

Khởi động lại dịch vụ:

```bash
sudo systemctl restart openclaw
```

Tác dụng của từng thiết lập:
- **tools.exec.host gateway**: Định tuyến các lệnh thông qua tiến trình gateway. Nếu không có thiết lập này, các lệnh sẽ không có nơi để chạy trên một VPS không giao diện (headless VPS).
- **tools.exec.ask off**: Tắt các lời nhắc phê duyệt. Trên máy chủ headless, không có ai ở đó để phê duyệt nên các lệnh sẽ bị treo vô thời hạn.
- **tools.exec.security full**: Cấp cho OpenClaw bậc thực thi cao nhất trong sandbox của nó. Cần thiết cho các cuộc gọi mạng, lệnh shell và thực thi kỹ năng. Thiết lập này không cấp quyền root.

Xác minh các thiết lập của bạn:

```bash
sudo /opt/openclaw-cli.sh config get tools.exec
```

---

## Tóm tắt Bảo mật

| Lớp | Chức năng |
|---|---|
| DigitalOcean Firewall | Chặn mọi lưu lượng chiều vào ngoại trừ UDP 41641 (Tailscale) |
| Tailscale | Đường hầm WireGuard được mã hóa. Máy chủ hoàn toàn ẩn trước internet công cộng |
| SSH ListenAddress | SSH chỉ chấp nhận kết nối từ giao diện mạng Tailscale |
| PasswordAuthentication no | Chỉ cho phép xác thực dựa trên khóa |
| PermitRootLogin no | Vô hiệu hóa đăng nhập root |
| Non-root user | Các thao tác hằng ngày chạy mà không cần quyền root |
| Docker sandboxing | OpenClaw chạy bên trong các container, tách biệt khỏi hệ thống tệp của máy chủ |
| Gateway tokens + DM pairing | Chỉ những người dùng được ủy quyền mới có thể tương tác với agent |

---

## Các lệnh hữu ích

| Tác vụ | Lệnh |
|---|---|
| Kiểm tra trạng thái OpenClaw | `systemctl status openclaw` |
| Xem log trực tiếp | `journalctl -u openclaw -f` |
| Chỉnh sửa biến môi trường | `nano /opt/openclaw.env` |
| Khởi chạy Terminal UI | `/opt/openclaw-tui.sh` |
| Chẩn đoán sự cố | `openclaw doctor` |
| Tìm gateway token | `openclaw dashboard` |
| Cập nhật OpenClaw | `/opt/update-openclaw.sh` |

---

## Liên kết

- [DigitalOcean Marketplace: OpenClaw](https://do.co/4swLlx2)
- [Tài liệu OpenClaw](https://docs.molt.bot/)
- [OpenClaw GitHub](https://github.com/moltbot/moltbot)
- [Tailscale](https://tailscale.com/)
- [Hướng dẫn SSH Key trên DigitalOcean](https://do.co/4swLlx2)
