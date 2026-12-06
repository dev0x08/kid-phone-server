# Hướng dẫn kỹ thuật — Máy chủ quản trị

Tổng quan tiếng Việt dành cho người duy trì bản Việt hóa. [CLAUDE.md](CLAUDE.md) cung cấp các mục kiến trúc, hợp đồng API và ghi chú lịch sử bằng tiếng Việt, có liên kết bản gốc đầy đủ để đối chiếu.

## Kiến trúc và công nghệ

- Rust + Axum xử lý HTTP; SQLite qua sqlx lưu dữ liệu; Askama tạo HTML phía máy chủ và kiểm tra template khi biên dịch. Sửa template cần biên dịch lại máy chủ.
- `tower-sessions` quản lý phiên của quản trị viên, mật khẩu dùng Argon2 và yêu cầu xác thực hai lớp TOTP.
- Phiên quản trị web và token thiết bị là hai cơ chế xác thực riêng. Không dùng chung token hoặc bỏ qua xác thực.
- Mã đăng ký dùng một lần; API thiết bị dưới `/api/devices/*`. Giữ nguyên đường dẫn, trường JSON, enum, tên bảng và mã lỗi khi Việt hóa.
- Chính sách do phụ huynh đặt trên máy chủ; điện thoại đồng bộ và thực thi các quy tắc đã lưu. Các thao tác phụ thuộc kết nối mạng không được báo thành công trước khi có xác nhận.
- `templates/` chứa giao diện HTML, `static/` chứa JavaScript, CSS và tài nguyên PWA. PWA không lưu trang quản trị hoặc token trong bộ nhớ đệm ngoại tuyến.
- `migrations/` chứa lược đồ cơ sở dữ liệu; `src/handlers/` chứa các bộ xử lý HTTP; `deploy/` chứa script triển khai Linux.

## Chạy và kiểm thử

Sao chép `.env.example` thành `.env`, cấu hình tài khoản quản trị và chạy `cargo run`. Không commit tệp .env hoặc thông tin xác thực. Kiểm tra với `cargo build --locked`, `cargo test --locked` và `cargo fmt --check`.

Máy chủ mặc định lắng nghe tại `127.0.0.1:3100`. Đọc [DEPLOY.md](DEPLOY.md) để triển khai trên Linux/Pi. Script cài đặt gốc tải bản phát hành của upstream, không mặc định tải bản Việt hóa. Bản chuyển đổi serverless chưa được triển khai.

## Quyền riêng tư và bảo mật

Chỉ quản lý thiết bị có thẩm quyền và minh bạch về chính sách với trẻ; duy trì khả năng liên lạc khẩn cấp. Không công khai trang quản trị hoặc dữ liệu của trẻ. Ưu tiên giới hạn thời gian và ứng dụng, không thu thập nội dung cá nhân không cần thiết. Kiểm thử bằng tài khoản và dữ liệu giả lập.

## Phạm vi

Đây là tài liệu tổng quan, không phải bản dịch đầy đủ của mọi ghi chú trong CLAUDE.md. Giữ nguyên mã nguồn, tên công nghệ, mã giao thức và văn bản giấy phép gốc.
