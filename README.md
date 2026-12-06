# Kids Device MDM — Trang quản trị dành cho phụ huynh

Máy chủ quản lý điện thoại Android tự lưu trữ, sử dụng [chế độ Device Owner](https://developer.android.com/work/dpc/build-dpc). Kết hợp với [kids-launcher-mdm](https://github.com/dev0x08/kids-launcher-mdm), launcher Android đồng thời là ứng dụng quản lý trên thiết bị. Kho mã nguồn này chứa trang web dành cho phụ huynh. Đây là bản Việt hóa của [dự án gốc](https://github.com/siesta5787/kid-phone-server).

Dự án được thiết kế để chạy trên phần cứng cấu hình thấp (Raspberry Pi Zero 2 W là thiết bị tham chiếu) và dễ sử dụng với phụ huynh không chuyên về kỹ thuật. Các cài đặt đều có biểu mẫu web, không cần thao tác trực tiếp với cơ sở dữ liệu.

## Tính năng

- **Thiết lập điện thoại qua Wi-Fi:** trên điện thoại vừa khôi phục cài đặt gốc, sử dụng tính năng gỡ lỗi không dây và quy trình ghép nối QR của máy chủ để thiết lập thiết bị. Tài liệu gốc ghi nhận hỗ trợ Android 14+, bao gồm GrapheneOS và các thiết bị Google không hỗ trợ thiết lập QR trong trình thiết lập ban đầu.
- **Đăng ký thiết bị:** mã ngắn dùng một lần, dễ nhập, không bắt buộc quét QR hoặc nhập URL/token thủ công.
- **Danh sách ứng dụng được phép:** lấy từ danh sách ứng dụng đã cài mà thiết bị gửi về, hiển thị dưới dạng ô chọn thay vì nhập tên package.
- **Chế độ kiosk (khóa tác vụ):** cấu hình theo thiết bị các thành phần hệ thống khả dụng: thanh trạng thái, thông báo, nút Home, ứng dụng gần đây, menu nguồn và màn hình khóa.
- **Lịch ngủ và thời gian sử dụng:** khung giờ riêng cho ngày thường và cuối tuần.
- **Nhóm ứng dụng:** giới hạn thời gian hằng ngày và khung giờ dùng chung cho mỗi nhóm ứng dụng; điện thoại cần cấp quyền truy cập dữ liệu sử dụng để đếm thời gian.
- **Khóa và mở khóa:** phụ huynh có thể điều chỉnh thời gian sử dụng từ trang thiết bị; quy tắc đã đồng bộ tiếp tục được áp dụng khi điện thoại ngoại tuyến.
- **Lọc nội dung:** quản lý danh sách tên miền và bộ lọc DNS chạy cục bộ trên điện thoại.
- **PIN dự phòng ngoại tuyến:** phụ huynh có thể khôi phục quyền sử dụng khi chính sách hoặc bản cập nhật khiến điện thoại mất kết nối.
- **Cài đặt ứng dụng nhắn tin:** bản gốc tích hợp Kids MDM IM, có danh sách liên hệ được duyệt, quản lý cuộc gọi và thông báo MollySocket. Bản gốc cũng có chức năng xem nội dung hội thoại; cần đánh giá quyền riêng tư và sự minh bạch trước khi sử dụng hoặc triển khai.
- **Cập nhật launcher:** máy chủ phân phối bản cập nhật qua API Device Owner khi thiết bị đồng bộ.
- Xác thực hai lớp bắt buộc cho quản trị viên, khóa tài khoản, nhật ký IP bị chặn và sao lưu theo lịch.
- Chạy trên [Box](https://github.com/siesta5787/pi2zeroserver), hỗ trợ HTTPS qua Tailscale và quản lý cập nhật trong trang **Cập nhật phần mềm**.
- Có thể cài như PWA; giao diện ưu tiên thiết bị di động, thanh điều hướng dưới và chủ đề sáng/tối theo thiết bị.

## Công nghệ

Rust + [Axum](https://github.com/tokio-rs/axum) + SQLite (qua `sqlx`, chế độ WAL) + [Askama](https://github.com/askama-rs/askama) để tạo HTML phía máy chủ và kiểm tra template khi biên dịch. Không cần framework JavaScript hoặc bước build frontend riêng. Phiên đăng nhập dùng `tower-sessions`, mật khẩu quản trị được băm bằng `argon2`.

## Triển khai

Xem [DEPLOY.md](DEPLOY.md) để đọc hướng dẫn triển khai bằng tiếng Việt. Phương án gốc: cài [Box](https://github.com/siesta5787/pi2zeroserver) và cung cấp liên kết `github.com/siesta5787/kid-phone-server`. Bản phát hành upstream được ký bằng khóa có fingerprint **`344a e11a 0a68 15f2 5b14`**; đối chiếu fingerprint trước khi xác nhận. Dấu vân tay này không phải khóa của bản Việt hóa.

Nếu không dùng Box, trên Raspberry Pi 64-bit hoặc Linux aarch64, xem và kiểm tra script cài đặt upstream tại [deploy/install.sh](https://github.com/siesta5787/kid-phone-server/blob/master/deploy/install.sh) trước khi thực thi. Script của upstream cài bản phát hành upstream, không phải bản fork Việt hóa.

Máy chủ sử dụng dịch vụ systemd và mặc định chỉ lắng nghe tại `127.0.0.1:3100`. Có thể dùng [Tailscale](https://tailscale.com/) hoặc reverse proxy/VPN riêng để truy cập từ xa. Khi cài lần đầu, máy chủ cung cấp mật khẩu quản trị dùng một lần; cần đổi mật khẩu và thiết lập xác thực hai lớp.

## Phát triển

```bash
cp .env.example .env
# Điền tên đăng nhập và mật khẩu quản trị
cargo run
```

Xem [hướng dẫn kỹ thuật tiếng Việt](HUONG-DAN-KY-THUAT.md) để nắm kiến trúc và [CLAUDE.md](CLAUDE.md) để tra cứu hợp đồng API chi tiết của dự án gốc.

### Kiểm tra trước khi phát hành

```bash
cargo build --locked
cargo test --locked
cargo fmt --check
```

Chưa xác nhận kết quả biên dịch và kiểm thử của bản Việt hóa. Máy chủ hiện vẫn dùng Rust, SQLite và các tác vụ chạy nền. GitHub Pages không chạy được máy chủ này; chưa có bản chuyển đổi sang Cloudflare Workers hoặc Vercel. Không nhầm lệnh cài bản gốc với lệnh phát hành bản Việt hóa.

Kho mã nguồn Android: [dev0x08/kids-launcher-mdm](https://github.com/dev0x08/kids-launcher-mdm).

## Giấy phép

[GNU General Public License v3.0](LICENSE) hoặc mới hơn.

`vendor/gpapi/` là bản sửa đổi nhẹ của thư viện Google Play [gpapi](https://github.com/EFForg/rs-google-play) do EFF phát triển, theo giấy phép MIT. Xem `vendor/gpapi/LICENSE` và `vendor/gpapi/Cargo.toml` để biết chi tiết.
