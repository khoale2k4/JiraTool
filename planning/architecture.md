# Kiến trúc hệ thống (Architecture)

Tài liệu thiết kế kiến trúc kỹ thuật của hệ thống. Dành cho Agent để tham chiếu cấu trúc thư mục, luồng dữ liệu và thiết kế Database.

## 1. Cấu trúc thư mục (Dự kiến)
```text
JiraTool/
├── jira_tool/             # Thư mục project Django chính
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── worklog/               # App chính xử lý logic
│   ├── models.py          # Khai báo cấu trúc DB nội bộ
│   ├── views.py           # Class-based / Function-based Views
│   ├── urls.py            # Routing cho module worklog
│   ├── services/
│   │   └── jira_api.py    # Service Layer: Tương tác với Jira REST API
│   └── utils.py           # Helper logic (xử lý lịch, date time)
├── templates/             # HTML Templates
│   ├── base.html
│   ├── components/        # Các template nhỏ được load bằng HTMX
│   └── worklog/
│       ├── dashboard.html
│       └── modal_logwork.html
├── static/                # CSS/JS nội bộ (nếu cần)
├── planning/              # Thư mục lưu cấu trúc planning (hiện tại)
├── manage.py
├── .env                   # Lưu biến môi trường (Credentials)
└── requirements.txt
```

## 2. Thiết kế Database Schema (Mô hình CSDL)
Cơ sở dữ liệu sử dụng SQLite, bao gồm các bảng (Models) chính:

- `Product`: (Tên dự án, Code, Mô tả)
- `UserProfile`: (OneToOne -> User Django, ProductID, JiraAccountID)
- `JiraQueryConfig`: (ProductID, QueryName, JQL_String, Is_Active)
- `TypeOfWork`: (Name, Code)
- `WorklogCommentTemplate`: (TypeID, ProductID, CommentTemplate)

**Ghi chú quan trọng:** Dữ liệu về Ticket và Worklog sẽ **KHÔNG** lưu ở Database cục bộ này. Chúng được fetch trực tiếp (hoặc thông qua cache server) từ Jira qua API để đảm bảo luôn realtime.

## 3. Luồng dữ liệu (Data Flow) - Màn hình Dashboard
1. User truy cập `/dashboard`.
2. `DashboardView` nhận request, kiểm tra Auth.
3. Dựa vào `UserProfile` của User, hệ thống xác định User thuộc `Product` nào và có `JQL_String` nào.
4. `DashboardView` gọi `JiraService.get_issues(JQL_String)`.
5. `JiraService` gọi Jira API -> Trả về danh sách Ticket và data Worklog tương ứng.
6. `DashboardView` parse data, tính toán grid lịch 2D (Ticket x Ngày).
7. Gửi Context Render ra Template HTML.

## 4. Stack UI (HTMX & Alpine)
- **Alpine.js**: Sử dụng thông qua attribute `x-data`. Dùng để làm các việc: bật/tắt Modal Log Work, xử lý dropdown menu, trạng thái loading UI client.
- **HTMX**: Sử dụng thông qua `hx-post`, `hx-target`. Khi submit form log work -> Bắn request POST -> Server gọi Jira API -> Server trả lại đoạn HTML của ô (Cell) vừa log -> HTMX tự động update ô đó trên giao diện (Không tải lại cả bảng).
