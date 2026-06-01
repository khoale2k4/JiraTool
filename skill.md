# Jira Worklog Calendar Tool - Required Skills for AI Agent

Để phát triển dự án này, AI Agent cần kích hoạt hoặc vận dụng các nhóm kỹ năng (skills) sau:

## 1. Django Framework & Architecture Skills
- Kỹ năng khởi tạo và cấu hình project Django (settings.py, urls, wsgi/asgi).
- Hiểu biết về Class-Based Views (CBV) và Function-Based Views (FBV).
- Kỹ năng cấu hình Authentication (Login/Logout, Session Management) sử dụng built-in Django Auth.
- Cấu hình và tùy biến trang Django Admin để quản lý các bảng dữ liệu nội bộ.

## 2. Data Modeling & Database (SQLite)
- Thiết kế Model cho `Product`, `UserProfile`, `JiraQueryConfig`, `TypeOfWork`, `WorklogCommentTemplate`.
- Hiểu về Relationships trong Django (ForeignKey, OneToOneField, ManyToManyField).
- Quản lý migration (`makemigrations`, `migrate`).

## 3. External API Integration (Jira REST API)
- Sử dụng thư viện `requests` để tương tác với các endpoint của Jira (GET tickets, POST worklog).
- Hiểu cách truyền tải Authentication Header (Basic Auth, OAuth hoặc Bearer Token).
- Kỹ năng xử lý JSON data response từ API Jira, mapping sang object Python để hiển thị lên UI.
- Viết JQL (Jira Query Language) để parse và fetch đúng ticket.

## 4. Frontend Engineering (HTMX, Alpine.js, TailwindCSS)
- Thiết lập layout base cho Django template.
- Tích hợp TailwindCSS vào Django project (qua CDN hoặc build process).
- Sử dụng **HTMX** (`hx-get`, `hx-post`, `hx-swap`) để xử lý submit data log work mà không reload.
- Sử dụng **Alpine.js** (`x-data`, `x-show`, `x-on:click`) để xây dựng các tương tác client side nhẹ nhàng như đóng/mở popup log work nhanh.

## 5. Performance Optimization & Caching
- Kỹ năng aggregate số giờ làm việc theo ngày, tuần để update UI nhanh chóng.
- Xây dựng cơ chế cache phía server (ví dụ dùng `django.core.cache`) để giảm tải cho Jira API.
