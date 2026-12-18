# ORANGEHRM AUTOMATION TESTING

## 1. Giới thiệu đề tài

- **Tên đề tài:** Kiểm thử tự động các chức năng đăng nhập và quản lý nhân viên trên hệ thống OrangeHRM.
- **Môn học:** Kiểm thử và đảm bảo chất lượng phần mềm.
- **Hệ thống được kiểm thử:** OrangeHRM Open Source Demo.
- **Website:** https://opensource-demo.orangehrmlive.com
- **Phương pháp kiểm thử:** Automation Testing.
- **Mô hình thiết kế:** Page Object Model (POM).
- **Ngôn ngữ lập trình:** Python.

Dự án được xây dựng nhằm tự động hóa quá trình kiểm thử các chức năng đăng nhập, đăng xuất và quản lý thông tin nhân viên trên hệ thống OrangeHRM bằng Selenium WebDriver và Pytest.

Framework hỗ trợ quản lý dữ liệu kiểm thử, thực thi test case, kiểm tra kết quả thực tế, tạo báo cáo HTML và lưu ảnh minh chứng tự động.

## 2. Mục tiêu dự án

- Áp dụng kiến thức kiểm thử phần mềm vào một hệ thống web thực tế.
- Xây dựng framework kiểm thử tự động theo mô hình Page Object Model.
- Tách biệt mã nguồn kiểm thử, dữ liệu kiểm thử và các thao tác giao diện.
- Kiểm tra các trường hợp hợp lệ và không hợp lệ.
- Kiểm tra thông báo lỗi và khả năng lưu trữ dữ liệu thông qua giao diện.
- Thực hiện Regression Testing và Retest.
- Tự động tạo báo cáo HTML và ảnh minh chứng.
- Nâng cao khả năng tái sử dụng và bảo trì mã nguồn.

## 3. Phạm vi kiểm thử

| STT | Nhóm chức năng | Test Case ID | Số lượng |
|---:|---|---|---:|
| 1 | Login & Logout | AUTO-LOGIN-01 đến AUTO-LOGIN-08 | 8 |
| 2 | Add Employee | AUTO-PIM-01 đến AUTO-PIM-07 | 7 |
| 3 | Search Employee | AUTO-PIM-08 đến AUTO-PIM-14 | 7 |
| 4 | Edit Employee | AUTO-PIM-15 đến AUTO-PIM-21 | 7 |
| 5 | Delete Employee | AUTO-PIM-22 đến AUTO-PIM-24 | 3 |
| | **Tổng cộng** | | **32** |

### 3.1. Login & Logout

- Đăng nhập bằng thông tin hợp lệ.
- Đăng nhập với Username không hợp lệ.
- Đăng nhập với Password không hợp lệ.
- Đăng nhập với cả Username và Password không hợp lệ.
- Bỏ trống Username.
- Bỏ trống Password.
- Bỏ trống cả Username và Password.
- Đăng xuất khỏi hệ thống.

### 3.2. Add Employee

- Thêm nhân viên với thông tin hợp lệ.
- Thêm nhân viên không có Middle Name.
- Bỏ trống First Name.
- Bỏ trống Last Name.
- Bỏ trống các trường bắt buộc.
- Thêm nhân viên có Employee ID bị trùng.
- Hủy thao tác thêm nhân viên.

### 3.3. Search Employee

- Tìm kiếm bằng Employee ID hợp lệ.
- Tìm kiếm bằng Employee Name hợp lệ.
- Tìm kiếm bằng Employee ID không tồn tại.
- Tìm kiếm bằng Employee Name không tồn tại.
- Tìm kiếm kết hợp Employee Name và Employee ID.
- Tìm kiếm khi không nhập tiêu chí lọc.
- Đặt lại bộ lọc bằng nút Reset.

### 3.4. Edit Employee

- Chỉnh sửa First Name hợp lệ.
- Chỉnh sửa Last Name hợp lệ.
- Chỉnh sửa Middle Name hợp lệ.
- Chỉnh sửa First Name thành giá trị rỗng.
- Chỉnh sửa Last Name thành giá trị rỗng.
- Chỉnh sửa đồng thời First Name và Last Name.
- Kiểm tra tính duy trì của dữ liệu sau khi chỉnh sửa.

### 3.5. Delete Employee

- Xóa một nhân viên.
- Xóa đồng thời nhiều nhân viên.
- Kiểm tra nhân viên đã xóa không xuất hiện trở lại sau khi tải lại trang hoặc đăng nhập lại.

Hai trường hợp hủy thao tác xóa một nhân viên và hủy thao tác xóa nhiều nhân viên không thuộc phạm vi Automation hiện tại.

## 4. Công nghệ và công cụ sử dụng

| Công nghệ / Công cụ | Phiên bản | Mục đích |
|---|---|---|
| Python | 3.13.8 | Ngôn ngữ lập trình |
| Selenium | 4.55.0 | Tự động hóa trình duyệt |
| Pytest | 9.2.0 | Tổ chức và thực thi test case |
| pytest-html | 4.2.0 | Tạo báo cáo HTML |
| pytest-metadata | 3.1.1 | Quản lý thông tin môi trường kiểm thử |
| python-dotenv | 1.2.4 | Quản lý cấu hình môi trường |
| Google Chrome | | Trình duyệt kiểm thử |
| Visual Studio Code | | Phát triển mã nguồn |
| JSON | | Lưu trữ dữ liệu kiểm thử |
| Microsoft Excel | | Quản lý test case và tổng hợp kết quả |
| Jira | | Quản lý công việc kiểm thử |
| Windows 11 | | Hệ điều hành thực thi |

## 5. Kiến trúc kiểm thử

Dự án sử dụng mô hình Page Object Model nhằm tách biệt các thao tác trên giao diện với logic kiểm thử.

```text
                PYTEST TEST CASES
                       |
                       v
                PAGE OBJECT MODEL
                       |
                       v
                   BASE PAGE
                       |
                       v
               SELENIUM WEBDRIVER
                       |
                       v
                  GOOGLE CHROME
                       |
                       v
                 ORANGEHRM DEMO
```

Các thành phần hỗ trợ:

```text
Test Data (JSON) -----> Test Cases
Environment (.env) ---> Configuration
conftest.py ----------> Fixtures / WebDriver
Screenshot Utility ---> Screenshot Evidence
pytest-html ----------> HTML Report
```

### 5.1. Base Page

Base Page chứa các phương thức thao tác dùng chung:

- Mở trang web.
- Tìm kiếm phần tử.
- Nhập dữ liệu.
- Nhấn nút.
- Lấy nội dung phần tử.
- Kiểm tra trạng thái hiển thị.
- Explicit Wait.
- Tải lại trang.
- Chụp ảnh màn hình.

### 5.2. Page Objects

Mỗi Page Object chịu trách nhiệm quản lý locator và thao tác của một trang hoặc nhóm chức năng cụ thể.

| Page Object | Trách nhiệm |
|---|---|
| BasePage | Các thao tác Selenium dùng chung |
| LoginPage | Đăng nhập và kiểm tra thông báo lỗi |
| DashboardPage | Dashboard, điều hướng và đăng xuất |
| PIMPage | Danh sách, tìm kiếm và xóa nhân viên |
| AddEmployeePage | Nhập thông tin và thêm nhân viên |
| PersonalDetailsPage | Xem và chỉnh sửa thông tin nhân viên |

### 5.3. Test Cases

Các test case sử dụng Page Objects để thực hiện thao tác và sử dụng assertion để so sánh kết quả thực tế với kết quả mong đợi.

### 5.4. Test Data

Dữ liệu kiểm thử được quản lý bằng file JSON. Một số test case sử dụng UUID để tạo dữ liệu nhân viên riêng biệt, giảm khả năng trùng Employee ID và hạn chế phụ thuộc vào dữ liệu có sẵn.

## 6. Cấu trúc thư mục dự án

```text
KiemThu_dan/
|
|-- pages/
|   |-- __init__.py
|   |-- base_page.py
|   |-- login_page.py
|   |-- dashboard_page.py
|   |-- pim_page.py
|   |-- add_employee_page.py
|   `-- personal_details_page.py
|
|-- tests/
|   |-- __init__.py
|   |-- test_login.py
|   |-- test_add_employee.py
|   |-- test_search_employee.py
|   |-- test_edit_employee.py
|   `-- test_delete_employee.py
|
|-- test_data/
|   |-- login_data.json
|   `-- employee_data.json
|
|-- utils/
|   |-- __init__.py
|   `-- screenshot.py
|
|-- reports/
|-- screenshots/
|-- venv/
|
|-- .env
|-- .env.example
|-- .gitignore
|-- check_browser.py
|-- conftest.py
|-- pytest.ini
|-- requirements.txt
|-- HUONG_DAN_CAI_DAT_MOI_TRUONG.txt
`-- README.md
```

| Thành phần | Mô tả |
|---|---|
| pages/ | Các lớp Page Object |
| tests/ | Mã nguồn Automation Test Case |
| test_data/ | Dữ liệu kiểm thử |
| utils/ | Các tiện ích hỗ trợ |
| reports/ | Báo cáo HTML |
| screenshots/ | Ảnh minh chứng kiểm thử |
| conftest.py | Fixture, cấu hình WebDriver và cơ chế tạo minh chứng |
| pytest.ini | Cấu hình Pytest và Markers |
| requirements.txt | Danh sách thư viện Python |
| .env | Cấu hình môi trường thực tế |
| .env.example | Mẫu cấu hình môi trường |
| .gitignore | Danh sách file và thư mục không đưa lên Git |
| check_browser.py | Kiểm tra khả năng khởi tạo trình duyệt |

## 7. Yêu cầu môi trường

Trước khi chạy dự án, cần chuẩn bị:

- Python 3.13.8 hoặc phiên bản tương thích với các thư viện trong requirements.txt.
- Google Chrome.
- Kết nối Internet.
- PowerShell hoặc Terminal.
- Visual Studio Code hoặc trình soạn thảo mã nguồn tương đương.

Selenium Manager hỗ trợ quản lý ChromeDriver tự động khi khởi tạo Selenium WebDriver, nếu môi trường và kết nối mạng đáp ứng yêu cầu.

## 8. Hướng dẫn cài đặt

### Bước 1: Mở thư mục dự án

Mở thư mục KiemThu_dan bằng Visual Studio Code, sau đó mở Terminal tại thư mục gốc.

### Bước 2: Kiểm tra Python

```powershell
python --version
```

### Bước 3: Tạo môi trường ảo

```powershell
python -m venv venv
```

### Bước 4: Kích hoạt môi trường ảo

```powershell
.\venv\Scripts\Activate.ps1
```

Nếu PowerShell chặn việc thực thi script, có thể cho phép trong phiên Terminal hiện tại:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Sau đó thực hiện lại lệnh kích hoạt môi trường ảo.

### Bước 5: Cài đặt thư viện

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Bước 6: Tạo file cấu hình môi trường

Nếu chưa có file .env, thực hiện:

```powershell
Copy-Item .env.example .env
```

Mở file .env và cập nhật thông tin đăng nhập phù hợp với hệ thống kiểm thử.

### Bước 7: Tạo thư mục lưu minh chứng nếu chưa tồn tại

```powershell
New-Item -ItemType Directory -Force -Path reports, screenshots
```

### Bước 8: Kiểm tra trình duyệt

```powershell
python check_browser.py
```

### Bước 9: Kiểm tra danh sách test case

```powershell
python -m pytest tests/ --collect-only -q
```

Kết quả mong đợi:

```text
32 tests collected
```

## 9. Cấu hình môi trường kiểm thử

Ví dụ nội dung file .env dành cho môi trường OrangeHRM Demo:

```env
BASE_URL=https://opensource-demo.orangehrmlive.com
USERNAME=Admin
PASSWORD=admin123
BROWSER=chrome
HEADLESS=false
EXPLICIT_WAIT=15
```

| Tham số | Ý nghĩa |
|---|---|
| BASE_URL | Địa chỉ hệ thống kiểm thử |
| USERNAME | Tài khoản đăng nhập |
| PASSWORD | Mật khẩu đăng nhập |
| BROWSER | Trình duyệt sử dụng |
| HEADLESS | Chạy trình duyệt có hoặc không có giao diện |
| EXPLICIT_WAIT | Thời gian chờ phần tử, tính bằng giây |

Framework hiện tại chỉ hỗ trợ Google Chrome.

Đặt HEADLESS=true nếu muốn thực thi kiểm thử mà không hiển thị cửa sổ trình duyệt.

File .env không được đưa lên Git. Khi chia sẻ mã nguồn, sử dụng .env.example để hướng dẫn cấu hình.

Thông tin đăng nhập Demo có thể thay đổi theo hệ thống tại thời điểm thực thi.

## 10. Hướng dẫn chạy Automation Testing

Tất cả lệnh được thực hiện tại thư mục gốc của dự án sau khi kích hoạt môi trường ảo.

### 10.1. Chạy toàn bộ test case

```powershell
python -m pytest tests/ -v -s
```

### 10.2. Chạy toàn bộ test case và tạo HTML Report

```powershell
python -m pytest tests/ -v -s --html=reports/FULL_REGRESSION_NEW.html --self-contained-html
```

### 10.3. Chạy nhóm Login & Logout

```powershell
python -m pytest tests/test_login.py -v -s --html=reports/LOGIN_NEW.html --self-contained-html
```

### 10.4. Chạy nhóm Add Employee

```powershell
python -m pytest tests/test_add_employee.py -v -s --html=reports/ADD_EMPLOYEE_NEW.html --self-contained-html
```

### 10.5. Chạy nhóm Search Employee

```powershell
python -m pytest tests/test_search_employee.py -v -s --html=reports/SEARCH_EMPLOYEE_NEW.html --self-contained-html
```

### 10.6. Chạy nhóm Edit Employee

```powershell
python -m pytest tests/test_edit_employee.py -v -s --html=reports/EDIT_EMPLOYEE_NEW.html --self-contained-html
```

### 10.7. Chạy nhóm Delete Employee

```powershell
python -m pytest tests/test_delete_employee.py -v -s --html=reports/DELETE_EMPLOYEE_NEW.html --self-contained-html
```

### 10.8. Chạy một test case cụ thể

Ví dụ chạy AUTO-PIM-14:

```powershell
python -m pytest tests/test_search_employee.py -k "test_auto_pim_14" -v -s
```

### 10.9. Chạy lại các test case thất bại gần nhất

```powershell
python -m pytest tests/ --lf -v -s
```

Tùy chọn --lf sử dụng lịch sử thất bại được lưu trong Pytest Cache.

## 11. Pytest Markers

Các Marker được khai báo trong pytest.ini:

| Marker | Mục đích |
|---|---|
| smoke | Kiểm thử các chức năng quan trọng |
| regression | Kiểm thử hồi quy |
| login | Kiểm thử đăng nhập |
| pim | Kiểm thử phân hệ PIM |
| positive | Kiểm thử trường hợp hợp lệ |
| negative | Kiểm thử trường hợp không hợp lệ |
| add_employee | Kiểm thử thêm nhân viên |
| search_employee | Kiểm thử tìm kiếm nhân viên |
| edit_employee | Kiểm thử chỉnh sửa nhân viên |
| delete_employee | Kiểm thử xóa nhân viên |

Ví dụ chạy các test case được gắn Marker regression:

```powershell
python -m pytest -m regression -v -s
```

Chạy các test case được gắn Marker positive:

```powershell
python -m pytest -m positive -v -s
```

Chạy các test case được gắn Marker negative:

```powershell
python -m pytest -m negative -v -s
```

Việc lựa chọn test case theo Marker phụ thuộc vào decorator được gắn trong mã nguồn. Để chạy đầy đủ 32 test case, sử dụng lệnh chạy toàn bộ thư mục tests/.

## 12. Cơ chế thực thi kiểm thử

Framework sử dụng Pytest Fixture để quản lý cấu hình và vòng đời trình duyệt.

- Fixture config có phạm vi session.
- Fixture driver có phạm vi function.
- Mỗi test case sử dụng một phiên trình duyệt riêng.
- Kích thước cửa sổ trình duyệt được thiết lập là 1920 x 1080.
- Thời gian chờ tải trang được thiết lập là 60 giây.
- Explicit Wait mặc định là 15 giây.
- Trình duyệt được đóng trong khối finally sau khi test case kết thúc.

Các test case sử dụng assertion để xác định kết quả PASS hoặc FAIL.

## 13. HTML Report và Screenshot Evidence

### 13.1. HTML Report

Báo cáo HTML được tạo bằng pytest-html và lưu trong thư mục reports/.

Báo cáo cung cấp:

- Tổng số test case.
- Số lượng Passed.
- Số lượng Failed.
- Số lượng Errors.
- Số lượng Skipped.
- Thời gian thực thi.
- Thông tin môi trường.
- Nhật ký kiểm thử.
- Ảnh minh chứng.

Tùy chọn --self-contained-html được sử dụng để tạo báo cáo HTML có thể mở độc lập.

### 13.2. Screenshot Evidence

Framework sử dụng hook pytest_runtest_makereport trong conftest.py để tự động chụp ảnh tại giai đoạn thực thi test case.

Ảnh được lưu trong thư mục screenshots/ với định dạng tên:

```text
test_name_STATUS_timestamp.png
```

Ví dụ:

```text
test_auto_pim_14_reset_employee_search_filters_PASSED_20261218_003348.png
```

Ảnh minh chứng tự động được chuyển sang Base64 và nhúng vào HTML Report.

Một số test case còn lưu thêm ảnh tại các bước quan trọng như:

- Trước và sau khi Reset.
- Thông báo kiểm tra dữ liệu bắt buộc.
- Trước khi xóa nhân viên.
- Hộp thoại xác nhận xóa.
- Sau khi xóa nhân viên.
- Sau khi tải lại trang.
- Sau khi đăng xuất và đăng nhập lại.

Cơ chế chụp ảnh tự động hiện tại hoạt động tại giai đoạn call của Pytest và chưa bao phủ đầy đủ các lỗi xảy ra trong giai đoạn setup hoặc teardown.

## 14. Kết quả kiểm thử cuối cùng

Ngày thực thi Full Regression cuối cùng: 18/12/2026.

| Nhóm chức năng | Tổng số | Passed | Failed | Pass Rate |
|---|---:|---:|---:|---:|
| Login & Logout | 8 | 8 | 0 | 100% |
| Add Employee | 7 | 7 | 0 | 100% |
| Search Employee | 7 | 7 | 0 | 100% |
| Edit Employee | 7 | 7 | 0 | 100% |
| Delete Employee | 3 | 3 | 0 | 100% |
| **Tổng cộng** | **32** | **32** | **0** | **100%** |

Kết quả thực thi:

```text
32 passed in 955.72s (0:15:55)
```

Báo cáo chính thức:

```text
reports/FULL_REGRESSION_REPORT_02.html
```

Mở báo cáo trên Windows:

```powershell
Start-Process .\reports\FULL_REGRESSION_REPORT_02.html
```

## 15. Full Regression và Retest

| Lần thực thi | Tổng số | Passed | Failed | Pass Rate | Thời gian |
|---|---:|---:|---:|---:|---:|
| Full Regression lần 1 | 32 | 30 | 2 | 93,75% | 1037,12 giây |
| Full Regression lần 2 | 32 | 32 | 0 | 100% | 955,72 giây |

### 15.1. AUTO-PIM-17 – Edit Middle Name

Trong lần Full Regression đầu tiên, test case gặp TimeoutException tại bước chờ trang Personal Details sau khi tạo nhân viên tiền điều kiện.

Test case được thực thi lại và đạt kết quả PASS mà không cần chỉnh sửa mã nguồn.

Nguyên nhân chính xác của lỗi Timeout chưa được xác định. Test case tiếp tục đạt PASS trong Full Regression lần 2.

### 15.2. AUTO-PIM-14 – Reset Employee Search Filters

Trong lần Full Regression đầu tiên, test case không tìm thấy nhân viên được chọn từ danh sách có sẵn khi tìm kiếm kết hợp Employee Name và Employee ID.

Biện pháp xử lý:

- Tạo nhân viên tiền điều kiện riêng cho test case.
- Sử dụng UUID để tạo tên và Employee ID.
- Xác minh chính xác nhân viên vừa tạo trước khi Reset.
- Bổ sung ảnh minh chứng trước và sau khi Reset.

Trong lần Retest tiếp theo, hai danh sách sau Reset và Search không bộ lọc có cùng 50 bản ghi nhưng khác nhau một Employee ID.

Do hệ thống Demo có dữ liệu dùng chung và kết quả phân trang có thể thay đổi, tiêu chí kiểm thử được điều chỉnh:

- Kiểm tra Employee Name được xóa.
- Kiểm tra Employee ID được xóa.
- Kiểm tra danh sách được mở rộng sau Reset.
- Kiểm tra Search không bộ lọc trả về nhiều bản ghi.
- Ghi nhận sự khác biệt giữa các Employee ID vào nhật ký thay vì yêu cầu hai danh sách giống nhau tuyệt đối.

Sau khi điều chỉnh, AUTO-PIM-14 đạt PASS trong Retest và Full Regression lần 2.

Trong lần Full Regression cuối cùng, hai danh sách có 50/50 Employee ID trùng khớp.

## 16. Các khó khăn và biện pháp xử lý

| Khó khăn | Biện pháp xử lý |
|---|---|
| Phần tử giao diện tải không đồng bộ | Sử dụng Explicit Wait |
| Employee ID bị trùng | Sử dụng UUID cho các test case cần dữ liệu độc lập |
| Giới hạn Employee ID tối đa 10 ký tự | Điều chỉnh độ dài dữ liệu sinh tự động |
| Input không được xóa hoàn toàn bằng clear() | Sử dụng Ctrl+A và Backspace |
| Dữ liệu bảng thay đổi trong quá trình tìm kiếm | Chờ trạng thái tải và kiểm tra kết quả |
| StaleElementReferenceException | Tìm lại phần tử trong quá trình chờ kết quả |
| Dữ liệu Demo không ổn định | Tạo dữ liệu tiền điều kiện riêng khi cần thiết |
| Khó xác định nguyên nhân test thất bại | Lưu nhật ký, HTML Report và Screenshot Evidence |

## 17. Giới hạn của dự án

- Dự án chỉ kiểm thử các chức năng thuộc phạm vi 32 Automation Test Case đã thiết kế.
- Framework hiện chỉ hỗ trợ Google Chrome.
- Hệ thống OrangeHRM Demo sử dụng dữ liệu dùng chung và có thể thay đổi trong quá trình thực thi.
- Kết quả kiểm thử phụ thuộc vào kết nối Internet và tốc độ phản hồi của hệ thống.
- Một số dữ liệu nhân viên được tạo trong quá trình kiểm thử chưa được tự động dọn dẹp sau khi kết thúc.
- Việc xác minh dữ liệu được thực hiện thông qua giao diện, không truy vấn trực tiếp cơ sở dữ liệu.
- AUTO-PIM-14 không còn yêu cầu hai danh sách Employee ID sau Reset và Search giống nhau tuyệt đối.
- Một số test case vẫn có khả năng bị ảnh hưởng bởi sự thay đổi dữ liệu Demo.
- Chưa triển khai kiểm thử hiệu năng, kiểm thử bảo mật và kiểm thử đa trình duyệt.

Kết quả 100% PASS chỉ phản ánh các test case đã thực thi trong phạm vi dự án, không khẳng định toàn bộ hệ thống OrangeHRM không có lỗi.

## 18. Hướng phát triển

- Mở rộng phạm vi Automation Testing sang các phân hệ khác.
- Bổ sung kiểm thử trên Firefox và Microsoft Edge.
- Tích hợp CI/CD để tự động thực thi Regression Testing.
- Tự động dọn dẹp dữ liệu kiểm thử.
- Sử dụng môi trường kiểm thử có dữ liệu được kiểm soát.
- Bổ sung API Testing.
- Tăng khả năng thu thập thông tin chẩn đoán khi xảy ra lỗi.
- Hỗ trợ thực thi song song trong môi trường phù hợp.
- Cải thiện khả năng bảo trì và tái sử dụng mã nguồn.

## 19. Kết luận

Dự án đã xây dựng được framework kiểm thử tự động cho hệ thống OrangeHRM bằng Python, Selenium WebDriver và Pytest theo mô hình Page Object Model.

Tổng cộng 32 Automation Test Case thuộc 5 nhóm chức năng đã được triển khai và thực thi.

Sau quá trình phân tích lỗi, Retest và Regression Testing, kết quả Full Regression cuối cùng đạt 32/32 test case PASS, tương ứng tỷ lệ thành công 100%.

Dự án đáp ứng các mục tiêu kiểm thử tự động trong phạm vi đã xác định, đồng thời cung cấp mã nguồn, dữ liệu kiểm thử, báo cáo HTML và ảnh minh chứng phục vụ quá trình đánh giá chất lượng phần mềm.