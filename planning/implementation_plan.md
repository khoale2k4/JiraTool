# Implementation Plan (Kế hoạch Triển khai Chi tiết)

File này sẽ được cập nhật liên tục với kế hoạch triển khai của tính năng hoặc module đang được tập trung phát triển hiện tại (Active Feature).

## Current Focus: Phase 1 - Setup Framework & Môi trường

### 1. Mục tiêu
Tạo ra một bộ khung Django sạch sẽ, thiết lập các biến môi trường cần thiết và chuẩn bị để bắt tay vào thiết kế database cho dự án.

### 2. Các bước triển khai (Step-by-step)
**Bước 1: Môi trường ảo (Virtualenv)**
- Khởi tạo thư mục `venv`.
- Kích hoạt `venv`.

**Bước 2: Cài đặt Dependencies**
- Sử dụng lệnh `pip install django requests python-dotenv`
- (Tuỳ chọn: `django-extensions` nếu cần hỗ trợ dev).
- Xuất danh sách cài đặt ra `requirements.txt`: `pip freeze > requirements.txt`

**Bước 3: Khởi tạo Project**
- Chạy: `django-admin startproject jira_tool .`
- Tạo app worklog: `python manage.py startapp worklog`

**Bước 4: Cấu hình `settings.py`**
- Thêm `'worklog'` vào `INSTALLED_APPS`.
- Cấu hình lại phần `TEMPLATES` để trỏ vào thư mục `BASE_DIR / 'templates'`.
- Khai báo thư mục tĩnh `STATICFILES_DIRS`.
- Thiết lập ngôn ngữ và timezone (ưu tiên múi giờ cục bộ hoặc UTC tùy yêu cầu).

**Bước 5: Thư mục gốc**
- Tạo thư mục `templates` ở ngoài cùng.
- Tạo thư mục `static`.
- Tạo file `.env` chứa `SECRET_KEY`, `JIRA_URL`, `JIRA_USERNAME`, `JIRA_API_TOKEN`.

### 3. Verification (Kiểm tra)
- Chạy `python manage.py runserver`.
- Truy cập `http://127.0.0.1:8000` và đảm bảo giao diện mặc định của Django hiển thị thành công.
- Không báo lỗi khi thiếu config.
