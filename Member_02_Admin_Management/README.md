# OrangeHRM Admin · Thành viên 2 (Huy)

Bộ kiểm thử UI dùng Python, Selenium và Pytest theo mô hình Page Object Model của `Member-01-Login-PIM`. Mỗi ca giữ mã gốc trong tab **Huy - Admin** của bảng phân công.

| Phân hệ | Ca tự động | Kiểm tra |
| --- | --- | --- |
| Admin → User Management → Users | UM01–UM04, UM06–UM07, UM11, UM14, UM17, UM20 | Tạo tài khoản, xác thực dữ liệu, tìm kiếm, vô hiệu hóa và xóa |
| Admin → Job → Work Shifts | WS01–WS03, WS06–WS07 | Thêm ca, xác thực tên và giờ kết thúc |

WS06 dùng chuỗi 51 ký tự để kiểm tra kỳ vọng có điều kiện trong bảng phân công, với giả định tên ca tối đa 50 ký tự. UM06 dùng mật khẩu 4 ký tự có đủ chữ hoa, chữ thường, số và ký tự đặc biệt để kiểm tra riêng thông báo độ dài tối thiểu.

## Kết quả thực thi

Lượt chạy đầy đủ trên OrangeHRM Demo đạt **15/15 PASS** trong 4 phút 02 giây. Báo cáo gồm 10 ca User Management, 5 ca Work Shifts và 15 ảnh minh chứng. [Báo cáo HTML](reports/FULL_ADMIN_REGRESSION_FINAL.html)

## Chạy kiểm thử

Dán cả khối sau vào một cửa sổ PowerShell trên máy này. Pytest chạy một lần, mở Chrome để bạn quan sát và lưu báo cáo tại `reports/ADMIN_RUN.html`.

```powershell
Set-Location 'E:\Tuan13.Kiemthu\OrangeHRM-Testing\Member_02_Admin_Management'
$env:CHROME_BINARY = 'E:\Google\Chrome\Application\chrome.exe'
$env:CHROMEDRIVER = "$PWD\.selenium\chromedriver\win64\158.0.8127.107\chromedriver.exe"
$env:HEADLESS = 'false'
.\.venv\Scripts\python.exe -m pytest --html=reports/ADMIN_RUN.html --self-contained-html
```

Nếu chưa có `.venv`, chạy hai lệnh cài đặt sau một lần trong thư mục `Member_02_Admin_Management`.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Đặt `HEADLESS` thành `true` để chạy Chrome ở chế độ nền. Khi chạy trên máy khác, chỉnh đường dẫn dự án, Chrome và ChromeDriver cho phù hợp. Cấu hình `BASE_URL` và thông tin đăng nhập có thể đặt trong `.env` theo `.env.example`.

Các ca User Management chọn nhân viên mẫu `John David Doe` từ ô **Employee Name**. Nếu chạy trên môi trường khác, đặt `ORANGEHRM_TEST_EMPLOYEE` bằng họ tên của một nhân viên mẫu có sẵn như hiển thị trong danh sách gợi ý. Fixture tạo tên riêng cho các tài khoản ESS và ca làm, rồi dọn các bản ghi do chính ca kiểm thử tạo ra sau khi chụp ảnh kết quả.

Chọn một phân hệ hoặc một ca bằng `-m user_management`, `-m work_shifts` hoặc `-k WS07`. Pytest lưu ảnh theo mã ca trong `screenshots/` và nhúng ảnh vào báo cáo HTML nếu có `--html`.
