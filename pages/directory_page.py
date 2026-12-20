from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from config import settings
from pages.base_page import BasePage


class DirectoryPage(BasePage):
    URL = settings.BASE_URL + "/directory/viewDirectory"

    NAME_FILTER = BasePage.input_by_label("Employee Name")
    SEARCH_BTN = BasePage.button("Search")
    RESET_BTN = BasePage.button("Reset")
    CARDS = (By.CSS_SELECTOR, ".orangehrm-directory-card")
    CARD_NAME = (By.CSS_SELECTOR, ".orangehrm-directory-card-header")
    RECORD_COUNT = (By.XPATH, "//span[contains(@class,'oxd-text') and contains(.,'Found')]"
                              "[not(ancestor::div[contains(@class,'oxd-toast')])]")
    NO_RECORDS = (By.XPATH,
                  "//*[normalize-space(text())='No Records Found'][not(ancestor::div[@role='listbox'])]")

    NAME_ERROR = (By.XPATH, "//span[normalize-space()='Invalid']")

    def open_page(self):
        self.open(self.URL)
        self.visible(self.NAME_FILTER)
        self.wait_loader_gone()
        self.wait_results()

    def wait_results(self, timeout=10):
        """Chờ có thẻ nhân viên hoặc thông báo không có kết quả."""
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: d.find_elements(*self.CARDS) or self.no_records_displayed())
        except TimeoutException:
            pass

    # ---------- đọc dữ liệu ----------
    def cards(self):
        return self.driver.find_elements(*self.CARDS)

    def card_names(self):
        return [e.text.strip() for e in self.driver.find_elements(*self.CARD_NAME)]

    def record_count_text(self):
        els = [e for e in self.driver.find_elements(*self.RECORD_COUNT) if e.is_displayed()]
        return els[0].text.strip() if els else ""

    def name_filter_value(self):
        return (self.visible(self.NAME_FILTER).get_attribute("value") or "").strip()

    def job_title_filter_text(self):
        return self.selected_dropdown_text("Job Title")

    def no_records_displayed(self):
        return any(e.is_displayed() for e in self.driver.find_elements(*self.NO_RECORDS))

    # ---------- thao tác ----------
    def enter_name(self, keyword):
        """Gõ tên + chọn gợi ý đầu tiên. Trả về tên đã chọn hoặc None."""
        return self.autocomplete_select(self.NAME_FILTER, keyword)

    def select_job_title(self, title):
        self.select_dropdown("Job Title", title)

    def click_search(self):
        self.click(self.SEARCH_BTN)
        self.wait_loader_gone()
        self.wait_results()

    def click_reset(self):
        self.click(self.RESET_BTN)
        self.wait_loader_gone()
        self.wait_results()

    def search_by_name(self, keyword):
        selected = self.enter_name(keyword)
        self.click_search()
        return selected

    def not_found_outcome(self, timeout=8):
        def check(d):
            if any(e.is_displayed() for e in d.find_elements(*self.NAME_ERROR)):
                return "invalid"
            if self.no_records_displayed() and not self.cards():
                return "no_records"
            return False
        try:
            return WebDriverWait(self.driver, timeout, poll_frequency=0.3).until(check)
        except TimeoutException:
            return None
