# Jira Worklog Calendar Tool - Rules & Guidelines

## 1. Framework & Architecture Rules (Django MVT)
- Tuân thủ chặt chẽ kiến trúc MVT của Django.
- Tránh viết logic gọi API bên ngoài trực tiếp trong Views. Cần tạo ra một **Service Layer** (ví dụ: `services/jira_api.py`) để đóng gói các logic tương tác với Jira REST API.
- Tối đa hóa việc sử dụng Django ORM cho các tác vụ lưu trữ nội bộ (SQLite).

## 2. Frontend Development Rules
- **Không sử dụng framework JS nặng** như React/Vue. Hệ thống ưu tiên sự đơn giản và tốc độ.
- Sử dụng **HTMX** để xử lý các tương tác AJAX (như submit form log work, phân trang, chuyển tháng) mà không cần reload trang.
- Sử dụng **Alpine.js** để xử lý trạng thái UI trên client (như ẩn/hiện modal, dropdown, sticky state).
- Thiết kế giao diện với **TailwindCSS** để có các component trực quan, hiện đại, chuẩn UI/UX. Giao diện Calendar phải có khả năng scroll tốt khi lượng ticket nhiều (Sticky header/column).

## 3. Jira API Integration Rules
- Tất cả request lên Jira API cần có cơ chế bắt lỗi (try-catch) rõ ràng, xử lý trường hợp API timeout, token hết hạn (401), hoặc không có quyền (403).
- Dữ liệu worklog và ticket **không** nên lưu trữ dài hạn trong database nội bộ để tránh đồng bộ hóa dữ liệu phức tạp. Dữ liệu này phải được load on-demand từ Jira.
- Áp dụng cơ chế **Caching** của Django (hoặc memory cache) nếu API response trả về chậm để tối ưu tốc độ load dashboard.

## 4. Database Rules
- SQLite chỉ dùng để lưu trữ metadata hệ thống:
  - Thông tin user nội bộ (Django User) và user mapping.
  - Thông tin Product, Group, JQL query config.
  - Các danh mục như: TypeOfWork, Comment Templates.

## 5. Code Quality & Clean Code
- Định dạng code Python theo chuẩn **PEP 8** (sử dụng Black/Flake8).
- Cung cấp **docstrings** rõ ràng cho mọi class, model và các hàm service phức tạp.
- Khai báo biến môi trường `.env` cho các thông tin nhạy cảm (Jira credentials, Django Secret Key). Không hardcode thông tin nhạy cảm vào source code.
