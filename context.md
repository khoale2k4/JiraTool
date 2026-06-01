# Jira Worklog Calendar Tool - Context

## 1. Giới thiệu
Jira Worklog Calendar Tool là hệ thống nội bộ được xây dựng nhằm hỗ trợ người dùng theo dõi và log work trên Jira nhanh chóng thông qua giao diện lịch trực quan. 
Hệ thống tập trung vào tối ưu thao tác log work, hiển thị effort theo ngày/tháng, giảm thời gian nhập liệu thủ công, và hỗ trợ quản lý worklog theo product/team.

## 2. Mục tiêu hệ thống
- Hiển thị ticket Jira của người dùng theo query do admin cấu hình.
- Hỗ trợ log work nhanh ngay trên giao diện lịch.
- Quản lý worklog theo ngày, tuần và tháng.
- Tự động điền comment theo loại công việc.
- Hỗ trợ quản lý nhiều product/team.
- Tối ưu trải nghiệm cho developer và team nội bộ.

## 3. Kiến trúc hệ thống
Hệ thống áp dụng mô hình Django MVT:
`Browser -> Django View -> Django Model -> Service Layer -> Jira REST API`

## 4. Công nghệ sử dụng
- **Backend Framework**: Django
- **Frontend**: Django Template, HTMX, Alpine.js
- **Database**: SQLite (cho dữ liệu cấu hình, metadata)
- **Styling**: TailwindCSS / Bootstrap
- **HTTP Client**: requests
- **Authentication**: Django Authentication
- **Jira Integration**: Jira REST API
- **Deployment**: Internal Server / Docker

## 5. Chức năng chính
- **Authentication**: Đăng nhập bằng username/password với Django Auth.
- **Product & Group Management**: Admin cấu hình product, group, assign user, và cấu hình JQL query cho từng product.
- **Jira Ticket Dashboard**: Hiển thị ticket lấy từ Jira API theo query cấu hình sẵn.
- **Calendar Worklog View**: Hiển thị worklog dạng lưới lịch (hàng ngang: ticket, cột dọc: ngày), hỗ trợ tổng giờ ngày/tuần/tháng.
- **Quick Worklog**: Log work trực tiếp tại ô lịch. Tự động điền comment theo loại công việc.
- **Admin Dashboard**: Giao diện Django Admin quản lý User, Group, Product, Jira Query, TypeOfWork, WorklogCommentTemplate.
