
import sys
import os
import unittest
import time

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), '..')
    )
)

import HtmlTestRunner

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.candidate_page import CandidatePage


class AddCandidateTest(unittest.TestCase):

    def setUp(self):

        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install())
        )

        self.driver.maximize_window()

        self.driver.get(
            "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
        )

        WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(
                (By.NAME, "username")
            )
        )

        os.makedirs("screenshots", exist_ok=True)

        os.makedirs("reports", exist_ok=True)

        self.login_page = LoginPage(self.driver)
        self.candidate_page = CandidatePage(self.driver)

        # LOGIN ADMIN

        self.login_page.login_to_system(
            "Admin", "admin123"
        )

        WebDriverWait(self.driver, 20).until(
            EC.url_contains("dashboard")
        )

    # ==================================================
    # REC01 - ADD CANDIDATE SUCCESS
    # ==================================================

    def test_add_candidate_success(self):

        self.candidate_page.open_recruitment()
        self.candidate_page.click_add_candidate()

        self.candidate_page.fill_candidate_info(
            fname="Automation",
            mname="QA",
            lname="Tester",
            email_text="automationqa@test.com"
        )

        self.candidate_page.click_save()

        time.sleep(5)

        self.driver.save_screenshot(
            "screenshots/REC01_Add_Candidate.png"
        )

        self.assertIn(
            "addCandidate",
            self.driver.current_url
        )

        page_text = self.driver.find_element(
            By.TAG_NAME, "body"
        ).text

        self.assertIn(
            "Automation QA Tester",
            page_text
        )

    # ==================================================
    # REC02 - BLANK FIRST NAME
    # ==================================================

    def test_blank_firstname(self):

        self.candidate_page.open_recruitment()
        self.candidate_page.click_add_candidate()

        self.candidate_page.fill_candidate_info(
            fname="",
            mname="QA",
            lname="Tester",
            email_text="automationqa@test.com",
            contact_text="0987654321"
        )

        self.candidate_page.click_save()

        self.assertTrue(
            self.candidate_page.is_first_name_error_displayed()
        )

        self.driver.save_screenshot(
            "screenshots/REC02_Blank_Firstname.png"
        )

    # ==================================================
    # REC03 - BLANK LAST NAME
    # ==================================================

    def test_blank_lastname(self):

        self.candidate_page.open_recruitment()
        self.candidate_page.click_add_candidate()

        self.candidate_page.fill_candidate_info(
            fname="Automation",
            mname="QA",
            lname="",
            email_text="automationqa@test.com",
            contact_text="0987654321"
        )

        self.candidate_page.click_save()

        self.assertTrue(
            self.candidate_page.is_last_name_error_displayed()
        )

        self.driver.save_screenshot(
            "screenshots/REC03_Blank_Lastname.png"
        )

    # ==================================================
    # REC04 - BLANK EMAIL
    # ==================================================

    def test_blank_email(self):

        self.candidate_page.open_recruitment()
        self.candidate_page.click_add_candidate()

        self.candidate_page.fill_candidate_info(
            fname="Automation",
            mname="QA",
            lname="Tester",
            email_text="",
            contact_text="0987654321"
        )

        self.candidate_page.click_save()

        self.driver.save_screenshot(
            "screenshots/REC04_Blank_Email.png"
        )

        self.assertTrue(
            self.candidate_page.is_email_error_displayed()
        )

    # ==================================================
    # REC05 - INVALID EMAIL
    # ==================================================

    def test_invalid_email_format(self):

        self.candidate_page.open_recruitment()
        self.candidate_page.click_add_candidate()

        self.candidate_page.fill_candidate_info(
            fname="Automation",
            mname="QA",
            lname="Tester",
            email_text="abc@",
            contact_text="0987654321"
        )

        self.candidate_page.click_save()

        self.driver.save_screenshot(
            "screenshots/REC05_Invalid_Email.png"
        )

        self.assertTrue(
            self.candidate_page.is_email_invalid_error_displayed()
        )

    # ==================================================
    # REC10 - SEARCH CANDIDATE BY NAME
    # ==================================================

    def test_search_candidate_by_name(self):

        self.candidate_page.open_recruitment()

        self.candidate_page.enter_search_keyword(
            keyword="Automation",
            expected_name="Automation QA Tester"
        )

        self.candidate_page.click_search(scroll=True)

        result = self.candidate_page.get_search_result_text()

        self.driver.save_screenshot(
            "screenshots/REC10_Search_Candidate.png"
        )

        self.assertIn(
            "Automation QA Tester",
            result,
            "Không tìm thấy đúng ứng viên cần tìm"
        )

    # ==================================================
    # REC12 - SEARCH CANDIDATE NOT FOUND
    # ==================================================

    def test_search_candidate_not_found(self):

        self.candidate_page.open_recruitment()

        self.candidate_page.enter_search_keyword(
            "ZZZZZZ99999",
            select_from_dropdown=False
        )

        time.sleep(2)

        self.candidate_page.select_no_records_found()

        self.candidate_page.click_search(scroll=False)

        self.driver.save_screenshot(
            "screenshots/REC12_Search_Not_Found.png"
        )

        self.assertTrue(
            self.candidate_page.is_candidate_name_invalid_displayed(),
            "Không hiển thị Invalid dưới Candidate Name"
        )

    # ==================================================
    # REC13 - UPDATE CANDIDATE EMAIL
    # ==================================================

    def test_update_candidate_email(self):

        # Bước 1: Mở Recruitment
        self.candidate_page.open_recruitment()

        # Bước 2: Tìm kiếm ứng viên
        self.candidate_page.enter_search_keyword(
            keyword="Automation",
            expected_name="Automation QA Tester"
        )

        # Bước 3: Nhấn Search
        self.candidate_page.click_search(scroll=True)

        # Bước 4: Nhấn biểu tượng con mắt View
        self.candidate_page.click_view_candidate()

        # Bước 5: Nhấn Edit trên trang hồ sơ
        self.candidate_page.click_edit_profile()

        # Bước 6: Cập nhật Email
        new_email = "automationqa_updated@test.com"

        self.candidate_page.update_candidate_email(
            new_email
        )

        # Bước 7: Nhấn Save
        self.candidate_page.click_save()

        time.sleep(3)

        self.driver.save_screenshot(
            "screenshots/REC13_After_Update.png"
        )

        # Bước 8: Quay lại danh sách Candidate
        self.candidate_page.open_recruitment()

        # Bước 9: Tìm lại ứng viên
        self.candidate_page.enter_search_keyword(
            keyword="Automation",
            expected_name="Automation QA Tester"
        )

        self.candidate_page.click_search(scroll=True)

        # Bước 10: Nhấn View để mở lại hồ sơ
        self.candidate_page.click_view_candidate()

        # Bước 11: Kiểm tra Email mới
        actual_email = (
            self.candidate_page.get_candidate_email()
        )

        self.driver.save_screenshot(
            "screenshots/REC13_Update_Candidate.png"
        )

        self.assertEqual(
            actual_email,
            new_email,
            "REC13 FAILED: Email mới chưa được lưu thành công"
        )

    # ==================================================
    # TEARDOWN
    # ==================================================

    def tearDown(self):

        if hasattr(self, "driver"):
            self.driver.quit()


if __name__ == "__main__":

    unittest.main(
        testRunner=HtmlTestRunner.HTMLTestRunner(
            output="reports",
            report_name="Candidate_Test_Report",
            report_title="OrangeHRM Recruitment Test Report"
        ),
        verbosity=2
    )
