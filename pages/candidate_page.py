from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import settings
from pages.base_page import BasePage


class CandidatePage(BasePage):
    LIST_URL = settings.BASE_URL + "/recruitment/viewCandidates"
    ADD_URL = settings.BASE_URL + "/recruitment/addCandidate"

    # ----- form thêm / sửa ứng viên -----
    FIELDS = {
        "first_name": (By.NAME, "firstName"),
        "middle_name": (By.NAME, "middleName"),
        "last_name": (By.NAME, "lastName"),
        "email": BasePage.input_by_label("Email"),
        "contact": BasePage.input_by_label("Contact Number"),
    }
    SAVE_BTN = BasePage.button("Save")
    EDIT_SWITCH = (By.XPATH, "//*[contains(@class,'oxd-switch-wrapper')]")
    SHORTLIST_BTN = BasePage.button("Shortlist")
    NOTES_TEXTAREA = (By.XPATH, "//textarea")
    STATUS_TEXT = (By.XPATH, "//p[contains(normalize-space(),'Status:')]")

    # ----- danh sách / tìm kiếm -----
    NAME_FILTER = BasePage.input_by_label("Candidate Name")
    SEARCH_BTN = BasePage.button("Search")
    ROWS = (By.CSS_SELECTOR, ".oxd-table-body .oxd-table-card")
    NO_RECORDS = (By.XPATH,
                  "//*[normalize-space(text())='No Records Found'][not(ancestor::div[@role='listbox'])]")

    NAME_ERROR = (By.XPATH, "//span[normalize-space()='Invalid']")

    # =============== điều hướng ===============
    def open_list(self):
        self.open(self.LIST_URL)
        self.visible(self.NAME_FILTER)
        self.wait_loader_gone()

    def open_add_form(self):
        self.open(self.ADD_URL)
        self.visible(self.FIELDS["first_name"])
        self.wait_loader_gone()

    # =============== thêm / sửa ===============
    def fill_form(self, data):
        """Điền các trường có trong `data` (khóa: first_name, middle_name, last_name, email, contact).
        Giá trị rỗng => xóa trắng ô đó (để test bỏ trống)."""
        for key, locator in self.FIELDS.items():
            if key in data:
                self.type_into(locator, data[key])
        if data.get("vacancy"):
            self.select_dropdown("Vacancy", data["vacancy"])
        elif data.get("pick_vacancy"):
            self.select_dropdown_first("Vacancy")

    def click_save(self):
        self.click(self.SAVE_BTN)

    def add_candidate(self, data):
        self.open_add_form()
        self.fill_form(data)
        self.click_save()

    def wait_saved(self):
        """Lưu thành công => chuyển sang trang hồ sơ /addCandidate/<id> và dữ liệu đã nạp xong."""
        self.wait.until(EC.url_matches(r"(add|view)Candidate/\d+"))
        self.wait_loader_gone()
        self.wait.until(lambda d: self.get_value("first_name") != "")

    def is_still_on_add_form(self):
        import re
        return not re.search(r"(add|view)Candidate/\d+", self.driver.current_url)

    def get_value(self, key):
        return (self.visible(self.FIELDS[key]).get_attribute("value") or "").strip()

    def get_field_error(self, key):
        return self.error_of(self.FIELDS[key])

    def enable_edit(self):
        self.click(self.EDIT_SWITCH)
        self.wait.until(lambda d: d.find_element(*self.FIELDS["first_name"]).is_enabled())

    def save_changes(self, expected_toast):
        self.click_save()
        return self.wait_toast(expected_toast)

    def reload_profile(self):
        self.driver.refresh()
        self.visible(self.FIELDS["first_name"])
        self.wait_loader_gone()
        self.wait.until(lambda d: self.get_value("first_name") != "")

    # =============== shortlist ===============
    def shortlist(self, notes="", expected_toast="Successfully Updated"):
        self.click(self.SHORTLIST_BTN)
        if notes:
            self.type_into(self.NOTES_TEXTAREA, notes)
        self.click(self.SAVE_BTN)
        return self.wait_toast(expected_toast)

    def get_status(self):
        return self.visible(self.STATUS_TEXT).text.strip()

    def wait_status_contains(self, text, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: text.lower() in d.find_element(*self.STATUS_TEXT).text.lower())
            return True
        except (TimeoutException, StaleElementReferenceException):
            return False

    # =============== tìm kiếm ===============
    def search_by_name(self, keyword):
        """Gõ tên, chọn gợi ý đầu tiên (nếu có) rồi bấm Search. Trả về tên đã chọn hoặc None."""
        selected = self.autocomplete_select(self.NAME_FILTER, keyword)
        self.click(self.SEARCH_BTN)
        self.wait_loader_gone()
        return selected

    def result_rows(self):
        return self.driver.find_elements(*self.ROWS)

    def wait_for_rows(self, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(lambda d: len(self.result_rows()) > 0)
        except TimeoutException:
            pass
        return self.result_rows()

    def no_records_displayed(self):
        els = self.driver.find_elements(*self.NO_RECORDS)
        return any(e.is_displayed() for e in els)

    def not_found_outcome(self, timeout=8):
        def check(d):
            if any(e.is_displayed() for e in d.find_elements(*self.NAME_ERROR)):
                return "invalid"
            if self.no_records_displayed() and not self.result_rows():
                return "no_records"
            return False
        try:
            return WebDriverWait(self.driver, timeout, poll_frequency=0.3).until(check)
        except TimeoutException:
            return None
