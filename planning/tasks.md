# Task Tracker (Chi tiết công việc)

Danh sách chi tiết các công việc cần thực hiện. AI Agent sẽ đánh dấu `[x]` khi hoàn thành một công việc. Sử dụng `[/]` cho các công việc đang tiến hành.

## Phase 1: Setup Framework & Môi trường
- [ ] Tạo môi trường ảo (virtualenv)
- [ ] Cài đặt các thư viện: `Django`, `requests`
- [ ] Chạy lệnh `django-admin startproject jira_tool .`
- [ ] Tạo app chính: `python manage.py startapp worklog`
- [ ] Khai báo app vào `INSTALLED_APPS` trong `settings.py`
- [ ] Cấu hình thư mục `templates` và `static` trong `settings.py`

## Phase 2: Models & Authentication
- [ ] Thiết kế và tạo model `Product` (Quản lý các dự án / nhóm làm việc)
- [ ] Thiết kế model `UserProfile` (Link với User của Django auth, lưu thông tin mapping)
- [ ] Thiết kế model `JiraQueryConfig` (Lưu câu JQL cho từng product)
- [ ] Thiết kế model `TypeOfWork` và `WorklogCommentTemplate`
- [ ] Đăng ký tất cả Models vào `admin.py` để quản lý qua Django Admin
- [ ] Chạy `makemigrations` và `migrate`
- [ ] Xây dựng View và Template cơ bản cho luồng Login / Logout

## Phase 3: Jira Integration Service
- [ ] Tạo file `services/jira_api.py`
- [ ] Khởi tạo class `JiraClient` nhận thông tin Auth (từ file `.env` hoặc DB)
- [ ] Implement hàm `get_issues(jql)` trả về danh sách ticket
- [ ] Implement hàm `add_worklog(issue_id, time_spent, comment)`
- [ ] Viết script test nhỏ (hoặc View test) để đảm bảo gọi API thành công

## Phase 4: Calendar Dashboard UI
- [ ] Dựng `base.html` (chứa navbar, include file Tailwind CSS CDN / Alpine.js / HTMX)
- [ ] Dựng `dashboard.html` (View chính sau khi đăng nhập)
- [ ] Tính toán logic Calendar (danh sách ngày trong tháng) ở phía View
- [ ] Hiển thị dạng bảng (Table/Grid): Hàng ngang là Ticket, Cột dọc là Ngày
- [ ] CSS cho sticky cột đầu tiên (Ticket name) và hàng đầu tiên (Ngày tháng)

## Phase 5: Quick Worklog & AJAX (HTMX)
- [ ] UI: Bấm vào một ô trống/đã log trên lịch sẽ mở Modal
- [ ] Component: Modal form bao gồm - Thời gian log, Type of work (Dropdown), Comment (Tự động điền theo Type)
- [ ] Logic: Dùng HTMX để submit form POST lên server không cần tải lại trang
- [ ] Backend: View tiếp nhận POST data -> gọi service `add_worklog` -> trả về UI snippet (ô lịch được update số giờ)

## Phase 6: Aggregate & Hoàn thiện
- [ ] Logic tổng hợp số giờ: Hàng dọc (theo ngày)
- [ ] Logic tổng hợp số giờ: Hàng ngang (theo ticket tuần/tháng)
- [ ] Thêm tính năng chọn/chuyển đổi tháng
- [ ] Kiểm tra tổng thể các luồng lỗi (API Jira die, Auth failed, ...)
