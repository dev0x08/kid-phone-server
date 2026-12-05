# Hướng dẫn triển khai

> Các lệnh và thông tin khóa ký bên dưới thuộc dự án upstream. Chưa có bản phát hành Việt hóa của bản fork; không dùng khóa upstream để xác minh một bản phát hành của fork.

## Khuyến nghị: chạy trên Box

[Box](https://github.com/siesta5787/pi2zeroserver) là ảnh hệ thống dựng sẵn cho Raspberry Pi Zero 2 W, chạy một ứng dụng, đưa ứng dụng vào mạng Tailscale qua HTTPS và duy trì cập nhật ứng dụng, hệ điều hành và Tailscale (cập nhật có chữ ký, tự quay lui nếu gặp sự cố). Không cần SSH.

1. Ghi ảnh Box vào thẻ SD và làm theo trình thiết lập (điểm phát Wi-Fi `Box-Setup-…` hướng dẫn các bước).
2. Trong mục **App** của Box, nhập `github.com/siesta5787/kid-phone-server`. Kiểm tra fingerprint khóa nhà phát hành là **`344a e11a 0a68 15f2 5b14`**, sau đó cài đặt.
3. Box hiển thị thông tin đăng nhập lần đầu (tên `admin` và mật khẩu tự tạo). Mở `https://<box-name>.<tailnet>.ts.net/` từ thiết bị trong tailnet, đăng nhập, đặt mật khẩu riêng và thiết lập xác thực hai lớp.

Sau đó, **Cài đặt → Cập nhật phần mềm** hiển thị và cài các bản cập nhật ứng dụng, hệ điều hành Box và Tailscale. Bản sao lưu nằm trên thẻ của Box; nên định kỳ tải bản sao sang nơi khác.

## Trên Raspberry Pi OS hoặc DietPi thông thường

Các bước sau để chạy Kids Device MDM trên Raspberry Pi Zero 2 W không dùng Box. Chỉ hỗ trợ 64-bit (aarch64). Ứng dụng không tự cập nhật ứng dụng hoặc hệ điều hành theo cách này: chạy lại trình cài để cập nhật ứng dụng và dùng công cụ hệ điều hành thông thường.

### 1. Cài đặt

Kết nối SSH tới Pi. Kiểm tra nội dung script upstream trước khi chạy:

```bash
curl -sSL https://raw.githubusercontent.com/siesta5787/kid-phone-server/master/deploy/install.sh | sudo bash
```

Script tải binary phát hành mới nhất, thiết lập dịch vụ chạy nền và tự khởi động cùng hệ thống, rồi in tên đăng nhập/mật khẩu quản trị. **Lưu mật khẩu**, cần dùng khi đăng nhập lần đầu (sau đó phải đổi ngay).

Mặc định ứng dụng chỉ lắng nghe cục bộ trên Pi (`127.0.0.1:3100`) để đảm bảo bảo mật.

### 2. Cho phép truy cập

Với truy cập HTTP qua tailnet, cần lưu ý ứng dụng mặc định bind localhost. Kiểm tra cấu hình bind trước khi sử dụng `http://<pi-tailscale-ip>:3100`; không mở cổng ra Internet.

Để có URL HTTPS (cần thiết khi cài trang quản trị dưới dạng PWA), dùng `tailscale serve`, **không dùng** `tailscale funnel` vì Funnel công khai dịch vụ trên Internet:

```bash
sudo tailscale serve --bg --https=443 http://127.0.0.1:3100
```

Bạn nhận URL `https://<hostname>.<tailnet>.ts.net`, chỉ truy cập từ tailnet của mình. Nếu cổng 443 đã dùng cho ứng dụng khác, chọn cổng khác, ví dụ `--https=8443`.

### Cập nhật

Chạy lại trình cài từ bước 1 để tải bản phát hành mới và khởi động lại ứng dụng, không thay đổi `.env` hoặc cơ sở dữ liệu.

### Lệnh hữu ích trên Pi

- Kiểm tra trạng thái: `systemctl status kid-phone-server`
- Xem nhật ký: `journalctl -u kid-phone-server -f`
- Khởi động lại: `sudo systemctl restart kid-phone-server`

### Sao lưu

Dùng trang **Sao lưu** trong Cài đặt để tạo bản sao theo yêu cầu, đặt lịch tự động và (trên Pi thông thường) tùy chọn sao chép dữ liệu sang ổ ngoài. Cơ sở dữ liệu nằm tại `/opt/kid-phone-server/data/kidphone.db`.

## Tùy chọn: thông báo đẩy Kids MDM IM (Signal) qua MollySocket

Nếu điện thoại sử dụng [Kids MDM IM](https://github.com/siesta5787/kids-mdm-im) hoặc [Molly](https://molly.im/) (hai ứng dụng Signal không phụ thuộc Google) và cần nhận thông báo mà không dùng Google/FCM, có thể dùng máy chủ [MollySocket](https://github.com/mollyim/mollysocket) chuyển tiếp qua [UnifiedPush](https://unifiedpush.org/). Đây là dự án độc lập theo AGPLv3, không được fork hoặc nhúng vào máy chủ này. Có thể chạy như dịch vụ riêng trên cùng Pi. Việc giữ riêng giúp tránh phải tự duy trì mã mạng nhạy cảm của giao thức Signal.

**Điều kiện:** bật **Thông báo đẩy cho ứng dụng khác** trong Cài đặt launcher trên điện thoại. MollySocket cần bộ phân phối UnifiedPush để đăng ký điểm nhận thông báo; launcher có thể đảm nhận vai trò đó mà không cần ứng dụng thứ hai.

1. Kiểm tra script upstream rồi cài như máy chủ chính:

   ```bash
   curl -sSL https://raw.githubusercontent.com/siesta5787/kid-phone-server/master/deploy/install_mollysocket.sh | sudo bash
   ```

   Script tạo dịch vụ systemd `mollysocket`, chỉ lắng nghe tại `127.0.0.1:8020` theo mặc định.

2. Cấp URL HTTPS tương tự bước 2, nhưng dùng cổng khác vì kid-phone-server đang dùng 443:

   ```bash
   sudo tailscale serve --bg --https=8443 http://127.0.0.1:8020
   ```

3. Để thiết lập thông báo, mở trang thiết bị trên máy chủ → **Cài đặt nhắn tin**, nhập `https://<hostname>.<tailnet>.ts.net:8443` làm địa chỉ MollySocket rồi lưu. Điện thoại tự chuyển sang UnifiedPush (launcher v0.59.0 và Kids MDM IM v0.15 trở lên).

   Hoặc trên điện thoại trong **Kids MDM IM**, chọn **UnifiedPush** ở màn hình thiết lập cách nhận tin mới, hoặc Cài đặt → Kiểm soát của phụ huynh → Cách nhận tin nhắn → Thay đổi. Nhập cùng địa chỉ HTTPS và nhấn Tiếp tục. Khi MollySocket đăng ký xong, màn hình báo UnifiedPush đang hoạt động; trong lúc đó ứng dụng duy trì kết nối riêng. Không cần QR.

   Với Molly thông thường: Cài đặt → Thông báo → phương thức nhận **UnifiedPush** → **Máy chủ MollySocket** → nhập cùng địa chỉ → quét QR được hiển thị.

**Cập nhật:** chạy lại lệnh cài tương ứng để tải binary mới và khởi động lại dịch vụ, giữ nguyên cấu hình và tài khoản đã đăng ký.

Cơ sở dữ liệu MollySocket nằm tại `/opt/mollysocket/data/db.sqlite`, riêng với dữ liệu kid-phone-server và không được sao lưu bởi trang Sao lưu của ứng dụng.

## Quyền riêng tư

Thông báo đẩy là tùy chọn. Chỉ triển khai các chức năng quản lý phù hợp với mục đích an toàn và giới hạn thời gian của trẻ; đảm bảo người dùng được thông báo rõ ràng về dữ liệu được thu thập. Không công khai trang quản trị hoặc khóa xác thực.
