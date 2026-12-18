py -m unittest tests.test_candidate -v

py -m unittest tests.test_candidate.AddCandidateTest.test_add_candidate_success -v

py -m unittest tests.test_candidate.AddCandidateTest.test_blank_firstname -v

py -m unittest tests.test_candidate.AddCandidateTest.test_blank_lastname -v

py -m unittest tests.test_candidate.AddCandidateTest.test_blank_email -v

py -m unittest tests.test_candidate.AddCandidateTest.test_invalid_email_format -v

py -m unittest tests.test_candidate.AddCandidateTest.test_search_candidate_by_name -v

py -m unittest tests.test_candidate.AddCandidateTest.test_search_candidate_not_found -v

py -m unittest tests.test_candidate.AddCandidateTest.test_update_candidate_email -v













self.contact_error = (
            By.XPATH,
            "//div[contains(@class,'oxd-input-group')][.//label[normalize-space()='Contact Number']]//span[contains(@class,'oxd-input-field-error-message')]"
        )

def is_contact_error_displayed(self):
        try:
            error = self.wait.until(
                EC.visibility_of_element_located(
                    self.contact_error
                )
            )
            return error.is_displayed()

        except Exception:
            return False

# REC06 - SỐ ĐIỆN THOẠI KHÔNG HỢP LỆ

    def test_invalid_contact_number(self):

        self.candidate_page.open_recruitment()

        self.candidate_page.click_add_candidate()

        self.candidate_page.fill_candidate_info(
            fname="Automation",
            mname="QA",
            lname="Tester",
            email_text="automationqa@test.com",
            contact_text="abc123"
        )

        time.sleep(1)

        # Nhấn Save
        self.candidate_page.click_save()

        time.sleep(2)

        # Kiểm tra thông báo lỗi Contact Number
        self.assertTrue(
            self.candidate_page.is_contact_error_displayed(),
            "Không hiển thị thông báo lỗi khi nhập số điện thoại không hợp lệ"
        )

        # Cuộn về đầu trang
        self.driver.execute_script(
            "window.scrollTo(0, 0);"
        )

        # Chụp ảnh kết quả
        self.driver.save_screenshot(
            "screenshots/REC06_Invalid_Contact.png"
        )



py -m unittest tests.test_candidate.AddCandidateTest.test_invalid_contact_number -v