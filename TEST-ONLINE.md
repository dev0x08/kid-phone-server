# Kiểm thử Web Server trực tuyến miễn phí

Môi trường Render Free chỉ dùng cho dữ liệu giả lập, không sử dụng điện thoại thật của trẻ hoặc dữ liệu cá nhân. SQLite và các tệp tải lên có thể mất khi instance ngủ, khởi động lại hoặc deploy; không dùng cho quản lý thiết bị thực tế.

## Triển khai thử nghiệm

Tạo Web Service từ repo này trên Render, chọn nhánh feature/cloud-test-build và gói Free, runtime Rust. Hoặc dùng render.yaml trên nhánh đó qua Blueprint. Đặt ADMIN_PASSWORD bằng mật khẩu riêng mạnh trong bảng Environment; không commit mật khẩu. BIND_ADDR=0.0.0.0:10000, DATABASE_URL=sqlite://data/kidphone.db, INSECURE_COOKIES=false. HTTPS do Render cung cấp.

Build: cargo build --release --locked
Start: ./target/release/kid_phone_server

Truy cập URL HTTPS được Render cấp, xác thực quản trị, đổi mật khẩu và bật TOTP theo yêu cầu. Kiểm thử giao diện với tên thiết bị giả và không bật giám sát nội dung. Không sử dụng QR hoặc tự cập nhật từ upstream để thử bản fork vì thông tin ký APK khác nhau.

## Kiểm thử CI

Workflow cloud-test.yml build, chạy cargo test và kiểm tra trang đăng nhập tiếng Việt cùng tệp SQLite trên runner Linux. Không triển khai hoặc công bố dữ liệu từ CI.

## Giới hạn

Render Free không có ổ đĩa bền vững, có thể ngủ sau thời gian không hoạt động. Đây chỉ là bản thử nghiệm giao diện và backend; không bảo đảm chính sách quản lý ổn định 24/7. Không chuyển sang gói trả phí nếu chưa được chấp thuận.
