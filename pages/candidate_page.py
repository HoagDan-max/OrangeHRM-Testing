
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class CandidatePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

        # LOCATORS

        self.menu_recruitment = (
            By.XPATH, "//span[text()='Recruitment']"
        )

        self.add_btn = (
            By.XPATH, "//button[contains(.,'Add')]"
        )

        self.first_name = (By.NAME, "firstName")
        self.middle_name = (By.NAME, "middleName")
        self.last_name = (By.NAME, "lastName")

        self.email = (
            By.XPATH,
            "//label[contains(text(),'Email')]/parent::div/following-sibling::div//input"
        )

        self.contact = (
            By.XPATH,
            "//label[contains(text(),'Contact Number')]/parent::div/following-sibling::div//input"
        )

        self.save_btn = (
            By.XPATH, "//button[normalize-space()='Save']"
        )

        # Validation Add Candidate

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

        self.edit_candidate_btn = (
            By.XPATH,
            "//div[@role='row'][.//div[normalize-space()='Automation QA Tester']]//button[.//i[contains(@class,'bi-pencil-fill')]]"
        )



    # ACTIONS

    def open_recruitment(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.menu_recruitment
            )
        ).click()

        self.wait.until(
            EC.url_contains("viewCandidates")
        )

        time.sleep(1)

    def click_add_candidate(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.add_btn
            )
        ).click()

        time.sleep(1)

    def fill_candidate_info(
        self, fname, mname, lname,
        email_text="", contact_text=""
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

        time.sleep(1)

        if email_text:
            self.driver.find_element(
                *self.email
            ).send_keys(email_text)

        if contact_text:
            self.driver.find_element(
                *self.contact
            ).send_keys(contact_text)

        time.sleep(2)

    def click_save(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.save_btn
            )
        ).click()

    # CHECK VALIDATION

    def is_first_name_error_displayed(self):

        try:
            error = self.wait.until(
                EC.visibility_of_element_located(
                    self.first_name_error
                )
            )
            return error.is_displayed()

        except Exception:
            return False

    def is_last_name_error_displayed(self):

        try:
            error = self.wait.until(
                EC.visibility_of_element_located(
                    self.last_name_error
                )
            )
            return error.is_displayed()

        except Exception:
            return False

    def is_email_error_displayed(self):

        try:
            error = self.wait.until(
                EC.visibility_of_element_located(
                    self.email_error
                )
            )
            return error.text.strip() == "Required"

        except Exception:
            return False

    def is_email_invalid_error_displayed(self):

        try:
            error = self.wait.until(
                EC.visibility_of_element_located(
                    self.email_error
                )
            )
            return error.is_displayed() and error.text.strip() != "Required"

        except Exception:
            return False

    # SEARCH CANDIDATE

    
    
    def enter_search_keyword(
        self,
        keyword,
        expected_name=None,
        select_from_dropdown=True
    ):

        box = self.wait.until(
            EC.element_to_be_clickable(self.search_box)
        )

        box.clear()
        box.send_keys(keyword)

        time.sleep(3)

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

                if expected_name and name.lower() == expected_name.lower():
                    matched = suggestion
                    break

            if matched is None:
                raise Exception(
                    f"Không tìm thấy gợi ý: {expected_name}"
                )

            matched.click()

            time.sleep(1)


    def select_no_records_found(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.invalid_suggestion
            )
        ).click()

        time.sleep(1)

    def click_search(self, scroll=True):

        self.wait.until(
            EC.element_to_be_clickable(
                self.search_btn
            )
        ).click()

        time.sleep(3)

        if scroll:
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});",
                self.wait.until(
                    EC.visibility_of_element_located(
                        self.table_result
                    )
                )
            )

            time.sleep(2)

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

        except Exception:
            return False
        
    
    # REC13 - CẬP NHẬT ỨNG VIÊN

    def click_edit_candidate(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.edit_candidate_btn
            )
        ).click()

        # Chờ trang chỉnh sửa hồ sơ
        self.wait.until(
            EC.visibility_of_element_located(
                self.email
            )
        )

        time.sleep(2)

    def update_candidate_email(self, new_email):

        email_box = self.wait.until(
            EC.visibility_of_element_located(
                self.email
            )
        )

        email_box.clear()
        email_box.send_keys(new_email)

        time.sleep(1)

    def get_candidate_email(self):

        email_box = self.wait.until(
            EC.visibility_of_element_located(
                self.email
            )
        )

        return email_box.get_attribute("value")

