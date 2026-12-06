# KidSpace — giao diện responsive

Giao diện tiếng Việt được thiết kế lại trên Askama và CSS/JS thuần, không thêm dịch vụ hoặc thư viện frontend chạy ở production.

- Desktop: sidebar từ 960px; tablet và mobile: thanh điều hướng dưới.
- Đồng bộ chủ đề hệ điều hành, có trạng thái focus, giảm chuyển động, nội dung bảng cuộn ngang.
- Đăng nhập mới, danh sách thiết bị/ứng dụng dạng lưới, tìm kiếm cục bộ, chi tiết thiết bị bố cục hai cột và một cột trên điện thoại.
- Các trang xác thực, cài đặt, biểu mẫu và bảng sử dụng hệ thống giao diện chung.
- Giữ nguyên route, trường form, API thiết bị, phiên xác thực, TOTP, cơ sở dữ liệu và chức năng hiện có. Không bổ sung thu thập dữ liệu.
- Thương hiệu giao diện tạm chọn KidSpace; không thay tên repository hoặc Android package.

## Kiểm thử
Workflow KidSpace UI test build Rust, chạy unit test, khởi động máy chủ cục bộ và chạy Playwright Chromium tại 320, 390, 768, 1440 px. Tài khoản và thiết bị là dữ liệu thử nghiệm, không dùng dữ liệu người thật. Ảnh kiểm thử trang đăng nhập trước khi nhập thông tin, danh sách thiết bị giả lập và cài đặt được xuất thành artifact. Không tự triển khai production.
