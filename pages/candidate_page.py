
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
import time


class CandidatePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

        # ================= LOCATORS =================

        self.menu_recruitment = (
            By.XPATH, "//span[normalize-space()='Recruitment']"
        )

        self.add_btn = (
            By.XPATH, "//button[contains(.,'Add')]"
        )

        self.first_name = (By.NAME, "firstName")
        self.middle_name = (By.NAME, "middleName")
        self.last_name = (By.NAME, "lastName")

        self.email = (
            By.XPATH,
            "//label[normalize-space()='Email']/ancestor::div[contains(@class,'oxd-input-group')]//input"
        )

        self.contact = (
            By.XPATH,
            "//label[normalize-space()='Contact Number']/ancestor::div[contains(@class,'oxd-input-group')]//input"
        )

        self.save_btn = (
            By.XPATH, "//button[normalize-space()='Save']"
        )

        # Validation

        self.first_name_error = (
            By.XPATH,
            "//input[@name='firstName']/ancestor::div[contains(@class,'oxd-input-group')]//span[contains(@class,'oxd-input-field-error-message')]"
        )

        self.last_name_error = (
            By.XPATH,
            "//input[@name='lastName']/ancestor::div[contains(@class,'oxd-input-group')]//span[contains(@class,'oxd-input-field-error-message')]"
        )

        self.email_error = (
            By.XPATH,
            "//div[contains(@class,'oxd-input-group')][.//label[normalize-space()='Email']]//span[contains(@class,'oxd-input-field-error-message')]"
        )

        # Search Candidate

        self.search_box = (
            By.XPATH,
            "(//input[@placeholder='Type for hints...'])[1]"
        )

        self.dropdown_item = (
            By.XPATH,
            "//div[@role='listbox']//div[@role='option']"
        )

        self.invalid_suggestion = (
            By.XPATH,
            "//div[@role='listbox']//*[contains(normalize-space(),'No Records Found')]"
        )

        self.search_btn = (
            By.XPATH,
            "//button[normalize-space()='Search']"
        )

        self.table_result = (
            By.XPATH,
            "//div[@role='table']"
        )

        self.candidate_name_invalid = (
            By.XPATH,
            "//div[contains(@class,'oxd-input-group')][.//label[normalize-space()='Candidate Name']]//span[contains(@class,'oxd-input-field-error-message')]"
        )

        # REC13 - View Candidate

        self.view_candidate_btn = (
            By.XPATH,
            "//div[@role='row'][.//div[normalize-space()='Automation QA Tester']]//button[.//*[contains(@class,'bi-eye-fill')]]"
        )

        # REC13 - Edit Candidate Profile

        self.profile_edit_btn = (
            By.CSS_SELECTOR,
            ".oxd-switch-input"
        )

    # ================= NAVIGATION =================

    def open_recruitment(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.menu_recruitment
            )
        ).click()

        self.wait.until(
            EC.url_contains("viewCandidates")
        )

    def click_add_candidate(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.add_btn
            )
        ).click()

        self.wait.until(
            EC.visibility_of_element_located(
                self.first_name
            )
        )

    # ================= ADD CANDIDATE =================

    def fill_candidate_info(
        self,
        fname,
        mname,
        lname,
        email_text="",
        contact_text=""
    ):

        self.wait.until(
            EC.visibility_of_element_located(
                self.first_name
            )
        ).send_keys(fname)

        self.driver.find_element(
            *self.middle_name
        ).send_keys(mname)

        self.driver.find_element(
            *self.last_name
        ).send_keys(lname)

        if email_text:
            self.driver.find_element(
                *self.email
            ).send_keys(email_text)

        if contact_text:
            self.driver.find_element(
                *self.contact
            ).send_keys(contact_text)

    def click_save(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.save_btn
            )
        ).click()

    # ================= VALIDATION =================

    def is_first_name_error_displayed(self):

        try:
            error = self.wait.until(
                EC.visibility_of_element_located(
                    self.first_name_error
                )
            )
            return error.is_displayed()

        except TimeoutException:
            return False

    def is_last_name_error_displayed(self):

        try:
            error = self.wait.until(
                EC.visibility_of_element_located(
                    self.last_name_error
                )
            )
            return error.is_displayed()

        except TimeoutException:
            return False

    def is_email_error_displayed(self):

        try:
            error = self.wait.until(
                EC.visibility_of_element_located(
                    self.email_error
                )
            )
            return error.text.strip() == "Required"

        except TimeoutException:
            return False

    def is_email_invalid_error_displayed(self):

        try:
            error = self.wait.until(
                EC.visibility_of_element_located(
                    self.email_error
                )
            )

            return (
                error.is_displayed()
                and error.text.strip() != "Required"
            )

        except TimeoutException:
            return False

    # ================= SEARCH CANDIDATE =================

    def enter_search_keyword(
        self,
        keyword,
        expected_name=None,
        select_from_dropdown=True
    ):

        box = self.wait.until(
            EC.element_to_be_clickable(
                self.search_box
            )
        )

        box.clear()
        box.send_keys(keyword)

        # Đợi dropdown tải kết quả
        time.sleep(7)

        if select_from_dropdown:

            suggestions = self.wait.until(
                EC.visibility_of_all_elements_located(
                    self.dropdown_item
                )
            )

            matched = None

            for suggestion in suggestions:

                name = suggestion.text.strip()

                print("Gợi ý tìm được:", name)

                if (
                    expected_name
                    and name.lower() == expected_name.lower()
                ):
                    matched = suggestion
                    break

            if matched is None:
                raise Exception(
                    f"Không tìm thấy gợi ý: {expected_name}"
                )

            matched.click()

    def select_no_records_found(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.invalid_suggestion
            )
        ).click()

    def click_search(self, scroll=True):

        self.wait.until(
            EC.element_to_be_clickable(
                self.search_btn
            )
        ).click()

        table = self.wait.until(
            EC.visibility_of_element_located(
                self.table_result
            )
        )

        if scroll:

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});",
                table
            )

    def get_search_result_text(self):

        table = self.wait.until(
            EC.visibility_of_element_located(
                self.table_result
            )
        )

        return table.text

    def is_candidate_name_invalid_displayed(self):

        try:
            error = self.wait.until(
                EC.visibility_of_element_located(
                    self.candidate_name_invalid
                )
            )

            return error.text.strip() == "Invalid"

        except TimeoutException:
            return False

    # ================= REC13 - UPDATE CANDIDATE =================

    def click_view_candidate(self):

        view_button = self.wait.until(
            EC.element_to_be_clickable(
                self.view_candidate_btn
            )
        )

        view_button.click()

        # Chờ mở trang hồ sơ ứng viên
        self.wait.until(
            EC.url_contains("addCandidate/")
        )

        print(
            "Đã mở hồ sơ:",
            self.driver.current_url
        )

    def click_edit_profile(self):

        # Chờ trang hồ sơ tải xong
        self.wait.until(
            EC.url_contains("addCandidate/")
        )

        # Tìm nút gạt Edit
        edit_button = self.wait.until(
            EC.presence_of_element_located(
                self.profile_edit_btn
            )
        )

        # Cuộn đến nút gạt
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            edit_button
        )

        # Chờ nút có thể tương tác
        self.wait.until(
            EC.element_to_be_clickable(
                self.profile_edit_btn
            )
        )

        edit_button.click()

        # Chờ Email có thể chỉnh sửa
        self.wait.until(
            lambda driver: driver.find_element(
                *self.email
            ).is_enabled()
        )

        print("Đã bật chế độ Edit thành công!")

    def update_candidate_email(self, new_email):

        email_box = self.wait.until(
            EC.element_to_be_clickable(
                self.email
            )
        )

        # Click vào ô Email
        email_box.click()

        # Chọn toàn bộ nội dung cũ
        email_box.send_keys(Keys.CONTROL, "a")

        # Xóa nội dung cũ
        email_box.send_keys(Keys.BACKSPACE)

        # Kiểm tra đã xóa chưa
        self.wait.until(
            lambda driver: driver.find_element(
                *self.email
            ).get_attribute("value") == ""
        )

        print("Email sau khi xóa: Đã trống")

        # Nhập Email mới
        email_box.send_keys(new_email)

        # Kiểm tra Email mới
        self.wait.until(
            lambda driver: driver.find_element(
                *self.email
            ).get_attribute("value") == new_email
        )

        actual_email = email_box.get_attribute("value")

        print("Email sau khi nhập:", actual_email)

    def get_candidate_email(self):

        email_box = self.wait.until(
            EC.visibility_of_element_located(
                self.email
            )
        )

        return email_box.get_attribute("value")

    def debug_edit_buttons(self):

        buttons = self.driver.find_elements(
            By.TAG_NAME, "button"
        )

        print("\n========== DANH SÁCH BUTTON ==========")

        for index, button in enumerate(buttons):

            print(
                f"Button {index}:",
                "Text =", button.text,
                "| Class =", button.get_attribute("class"),
                "| HTML =", button.get_attribute("outerHTML")
            )

        print("=====================================\n")
