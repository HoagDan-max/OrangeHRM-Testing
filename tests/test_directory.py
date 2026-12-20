import unittest

from pages.directory_page import DirectoryPage
from testdata.loader import load
from tests.base_test import BaseTest, run_with_html_report

DATA = load("directory_data")


class DirectoryTest(BaseTest):

    def setUp(self):
        super().setUp()
        self.directory_page = DirectoryPage(self.driver)
        self.directory_page.open_page()

    # DIR01 - Hiển thị danh bạ
    def test_dir01_display_directory(self):
        page = self.directory_page
        self.screenshot("DIR01_Display_Directory")

        self.assertIn("directory/viewDirectory", self.driver.current_url)
        self.assertTrue(page.visible(DirectoryPage.NAME_FILTER).is_displayed())
        self.assertTrue(page.visible(DirectoryPage.SEARCH_BTN).is_displayed())
        self.assertTrue(page.visible(DirectoryPage.RESET_BTN).is_displayed())
        self.assertGreater(len(page.cards()), 0, "Danh bạ không hiển thị nhân viên nào")
        self.assertIn("Found", page.record_count_text())

    # DIR02 - Tìm theo tên
    def test_dir02_search_by_name(self):
        page = self.directory_page
        selected = page.search_by_name(DATA["search"]["keyword"])
        names = page.card_names()
        self.screenshot("DIR02_Search_By_Name")

        self.assertTrue(selected, f"Không có gợi ý cho từ khóa '{DATA['search']['keyword']}'")
        self.assertGreaterEqual(len(names), 1, "Không có kết quả sau khi tìm")
        parts = selected.split()
        for n in names:
            self.assertTrue(parts[0] in n and parts[-1] in n,
                            f"Kết quả '{n}' không khớp nhân viên đã chọn '{selected}'")

    # DIR03 - Tìm nhân viên không tồn tại
    def test_dir03_search_not_found(self):
        page = self.directory_page
        page.search_by_name(DATA["not_found_name"])
        outcome = page.not_found_outcome()
        self.screenshot("DIR03_Search_Not_Found")

        self.assertIn(outcome, ("invalid", "no_records"),
                      "Không thấy 'Invalid' hay 'No Records Found' cho nhân viên không tồn tại")

    # DIR07 - Reset bộ lọc
    def test_dir07_reset_filter(self):
        page = self.directory_page
        cfg = DATA["reset"]
        count_before = page.record_count_text()

        page.select_job_title(cfg["job_title"])
        page.enter_name(cfg["keyword"])
        page.click_search()
        self.assertEqual(page.job_title_filter_text(), cfg["job_title"])

        page.click_reset()
        self.screenshot("DIR07_Reset_Filter")

        self.assertEqual(page.name_filter_value(), "")
        self.assertEqual(page.job_title_filter_text(), DATA["default_job_title_text"])
        self.assertEqual(page.record_count_text(), count_before,
                         "Số bản ghi sau Reset không trở về như ban đầu")


if __name__ == "__main__":
    run_with_html_report("Directory_Test_Report", "OrangeHRM Directory POM Automation Report")
