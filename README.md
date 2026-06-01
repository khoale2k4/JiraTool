# Jira Worklog Calendar Tool

Jira Worklog Calendar Tool là một ứng dụng quản lý nội bộ (Internal Tool) được xây dựng trên nền tảng **Django**, kết hợp với **HTMX** và **Alpine.js** để mang lại trải nghiệm người dùng hiện đại, siêu nhẹ, không cần reload trang (SPA-like experience). 

Dự án giúp tối ưu hóa việc chấm công (log work) trên Jira thông qua một giao diện lưới lịch 2D trực quan.

## ✨ Tính năng nổi bật

- **Giao diện lưới (Grid) trực quan:** Xem toàn bộ vé (ticket) theo hàng và ngày trong tháng theo cột.
- **Log Work siêu tốc:** Click vào bất kỳ ô ngày nào để bật popup và log work. Form nộp qua AJAX (HTMX) ngay lập tức cập nhật số giờ lên ô mà không cần tải lại trang.
- **Tự động điền Comment:** Chọn Type Of Work (ví dụ: Code, Fix bug, Meeting) thì nội dung comment sẽ được tự động điền sẵn dựa trên cấu hình Template.
- **Thống kê linh hoạt:** Tự động tính tổng số giờ log theo hàng (theo vé) và theo cột (theo ngày).
- **Siêu nhẹ & Nhanh:** KHÔNG React/Vue, KHÔNG Webpack/Vite. Giao diện được xử lý hoàn toàn bằng Django Templates, TailwindCSS (CDN), Alpine.js và HTMX.

## 🛠 Tech Stack
- **Backend:** Python 3, Django 6
- **Database:** SQLite (chỉ dùng lưu cấu hình nội bộ như Product, UserProfile, Config)
- **Frontend:** HTMX, Alpine.js, TailwindCSS
- **Integration:** Jira REST API (thư viện Requests)

---

## 🚀 Hướng dẫn cài đặt và chạy môi trường Local

### 1. Clone source code
```bash
git clone https://github.com/khoale2k4/JiraTool.git
cd JiraTool
```

### 2. Thiết lập Môi trường ảo (Virtualenv)
```bash
# Tạo môi trường ảo
python3 -m venv venv

# Kích hoạt môi trường (trên MacOS/Linux)
source venv/bin/activate

# Kích hoạt môi trường (trên Windows)
# venv\Scripts\activate
```

### 3. Cài đặt thư viện
```bash
pip install -r requirements.txt
```

### 4. Cấu hình biến môi trường (`.env`)
Tạo một file `.env` ở thư mục gốc của dự án (cùng cấp với `manage.py`) và điền các thông số bảo mật. Nội dung file `.env` mẫu:

```env
# Bắt buộc: Khóa bảo mật của Django (có thể sinh ngẫu nhiên)
SECRET_KEY=your-django-secret-key-here
# Bật chế độ Debug (True khi chạy local, False khi deploy)
DEBUG=True

# Lưu ý: 
# Hệ thống hiện tại yêu cầu từng User nhập Jira Password trực tiếp trên giao diện trình duyệt.
# Password được lưu an toàn tại LocalStorage, KHÔNG lưu vào cơ sở dữ liệu.
# Do đó không cần thiết lập tài khoản hay password Jira chung ở file .env này.
```

### 5. Khởi tạo Database & Admin
```bash
# Áp dụng các bảng dữ liệu
python manage.py migrate

# Tạo tài khoản Admin quản trị (Nhập username, email, password)
python manage.py createsuperuser
```

### 6. Khởi động Server
```bash
python manage.py runserver
```
Truy cập ứng dụng tại: `http://127.0.0.1:8000`

---

## ⚙️ Hướng dẫn cấu hình hệ thống (Dành cho Admin)

Lần đầu chạy ứng dụng, bạn cần chuẩn bị dữ liệu gốc thông qua trang Django Admin:

1. Đăng nhập trang Admin: `http://127.0.0.1:8000/admin/`
2. Tạo **Product** (Dự án/Team Jira).
3. Tạo cấu hình truy vấn JQL trong **JiraQueryConfig** để lọc các vé cần lấy.
4. Tạo **TypeOfWork** (Loại công việc, ví dụ: Coding, Fix Bug, Meeting).
5. Tạo **Comment Template** và liên kết với *TypeOfWork* tương ứng.
6. Tạo **UserProfile** cho User của bạn, nhập `jira_username`. Liên kết UserProfile với Product. Mật khẩu (`jira_password`) sẽ được User tự động điền trên giao diện trang chủ.
7. Trở lại trang chủ `http://127.0.0.1:8000` để bắt đầu log work trên Dashboard!

---

## 👨‍💻 Hướng dẫn cho Developer (Mở rộng tính năng)

Phiên bản MVP đã hoàn thiện về mặt luồng UI và System Architecture. Việc cần làm tiếp theo là hiện thực hóa logic gọi API Jira thật:

1. Chuyển sang nhánh dành cho API: `git checkout feature/jira-api-integration`
2. Mở file `worklog/services/jira_client.py`.
3. Viết ruột logic cho hàm `get_issues(jql)` để lấy danh sách ticket qua thư viện `requests`.
4. Viết ruột logic cho hàm `add_worklog(...)` để đẩy worklog lên Jira.
5. View `log_work` đã được thiết kế sẵn để hứng mọi `Exception` và trả lỗi màu đỏ lên UI (không sập web), do đó ở Client cứ thoải mái `raise Exception` nếu Jira từ chối kết nối.
