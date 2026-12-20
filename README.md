# OrangeHRM – Selenium + unittest (POM)

Kiểm thử tự động https://opensource-demo.orangehrmlive.com cho 2 module **Recruitment** và **Directory**
(cùng kiểu với file mẫu: `unittest` + Page Object + HtmlTestRunner).

## Cài đặt
```
py -m pip install -r requirements.txt
```

## Lệnh chạy (đứng ở thư mục gốc dự án)
```
py -m unittest tests.test_recruitment.RecruitmentTest.test_rec01_add_valid_candidate -v
py -m unittest tests.test_recruitment.RecruitmentTest.test_rec02_blank_first_name -v
py -m unittest tests.test_recruitment.RecruitmentTest.test_rec03_blank_last_name -v
py -m unittest tests.test_recruitment.RecruitmentTest.test_rec04_blank_email -v
py -m unittest tests.test_recruitment.RecruitmentTest.test_rec05_invalid_email_format -v
py -m unittest tests.test_recruitment.RecruitmentTest.test_rec10_search_candidate_by_name -v
py -m unittest tests.test_recruitment.RecruitmentTest.test_rec12_search_candidate_not_found -v
py -m unittest tests.test_recruitment.RecruitmentTest.test_rec13_update_candidate -v
py -m unittest tests.test_recruitment.RecruitmentTest.test_rec15_shortlist_candidate -v
py -m unittest tests.test_recruitment.RecruitmentTest.test_rec17_create_vacancy -v
py -m unittest tests.test_recruitment.RecruitmentTest.test_rec18_vacancy_blank_name -v

py -m unittest tests.test_directory.DirectoryTest.test_dir01_display_directory -v
py -m unittest tests.test_directory.DirectoryTest.test_dir02_search_by_name -v
py -m unittest tests.test_directory.DirectoryTest.test_dir03_search_not_found -v
py -m unittest tests.test_directory.DirectoryTest.test_dir07_reset_filter -v
```
Chạy cả module:
```
py -m unittest tests.test_recruitment -v
py -m unittest tests.test_directory -v
py -m unittest discover -s tests -v        (tất cả)
```
Chạy có báo cáo HTML (như file mẫu, báo cáo nằm trong `reports/`):
```
py -m tests.test_recruitment      (báo cáo module Recruitment)
py -m tests.test_directory        (báo cáo module Directory)
py run_all.py                     (1 báo cáo chung cho cả 15 TC)
```
Chạy ẩn trình duyệt: PowerShell `$env:HEADLESS=1` · CMD `set HEADLESS=1` rồi chạy lệnh như trên.

## Cấu trúc
```
config/settings.py          URL, tài khoản đăng nhập, timeout, headless
testdata/*.json             DỮ LIỆU TEST – sửa ở đây, không cần sửa code
testdata/loader.py          đọc JSON, thay {rand} bằng chuỗi ngẫu nhiên (tránh trùng dữ liệu)
pages/                      Page Object (base, login, candidate, vacancy, directory)
tests/base_test.py          setUp (mở Chrome + đăng nhập), tearDown (đóng, chụp ảnh khi fail)
tests/test_recruitment.py   REC01-05, 10, 12, 13, 15, 17, 18
tests/test_directory.py     DIR01, 02, 03, 07
screenshots/ , reports/     ảnh chụp và báo cáo HTML
```

## Đổi dữ liệu test
- `testdata/recruitment_data.json`: ứng viên hợp lệ, các case lỗi REC02-05, từ khóa tìm, dữ liệu cập nhật, vacancy...
- `testdata/directory_data.json`: từ khóa tìm, job title dùng cho Reset...
- Tài khoản đăng nhập: `config/settings.py` hoặc biến môi trường `OHRM_USER`, `OHRM_PASS`.

## Lưu ý
- Mỗi test tự tạo dữ liệu riêng (`{rand}`), không phụ thuộc test khác.
- REC12/DIR03 chấp nhận cả `Invalid` (ở ô tên) lẫn `No Records Found`.
