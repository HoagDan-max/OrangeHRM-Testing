import sys

from selenium.common.exceptions import (
    ElementClickInterceptedException,
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import settings

SELECT_ALL = Keys.COMMAND if sys.platform == "darwin" else Keys.CONTROL


class BasePage:
    """Các thao tác dùng chung cho mọi trang OrangeHRM (explicit wait, không dùng sleep)."""

    LOADER = (By.CSS_SELECTOR, ".oxd-form-loader, .oxd-loading-spinner")
    TOAST = (By.CSS_SELECTOR, ".oxd-toast")
    LISTBOX_OPTIONS = (
        By.XPATH,
        "//div[@role='listbox']//div[@role='option'] | "
        "//div[@role='listbox']//div[contains(@class,'autocomplete-option')]",
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, settings.TIMEOUT)

    # ---------- locator builders ----------
    @staticmethod
    def input_by_label(label):
        return (By.XPATH,
            f"//label[starts-with(normalize-space(.),'{label}')]"
            f"/ancestor::div[contains(concat(' ',normalize-space(@class),' '),' oxd-input-group ')][1]//input")

    @staticmethod
    def button(text):
        return (By.XPATH, f"//button[normalize-space()='{text}']")

    # ---------- chờ / click / nhập ----------
    def open(self, url):
        self.driver.get(url)

    def visible(self, locator, timeout=None):
        return WebDriverWait(self.driver, timeout or settings.TIMEOUT).until(
            EC.visibility_of_element_located(locator),
            message=f"Không thấy phần tử: {locator}")

    def click(self, locator):
        el = self.wait.until(EC.element_to_be_clickable(locator),
                             message=f"Không click được phần tử: {locator}")
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
        try:
            el.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", el)

    def clear_and_type(self, element, text):
        """clear() của Selenium không kích hoạt validation của Vue -> dùng Ctrl+A + Backspace."""
        element.click()
        element.send_keys(SELECT_ALL, "a")
        element.send_keys(Keys.BACKSPACE)
        if text:
            element.send_keys(text)

    def type_into(self, locator, text):
        self.clear_and_type(self.visible(locator), text)

    def wait_loader_gone(self, timeout=None):
        """Chờ spinner biến mất (nếu có xuất hiện)."""
        try:
            WebDriverWait(self.driver, 1.5).until(
                lambda d: any(e.is_displayed() for e in d.find_elements(*self.LOADER)))
        except (TimeoutException, StaleElementReferenceException):
            return

        def gone(d):
            try:
                return not any(e.is_displayed() for e in d.find_elements(*self.LOADER))
            except StaleElementReferenceException:
                return True
        WebDriverWait(self.driver, timeout or settings.TIMEOUT).until(gone)

    # ---------- toast ----------
    def wait_toast(self, expected_text, timeout=10):
        def has_toast(d):
            try:
                return any(expected_text.lower() in t.text.lower()
                           for t in d.find_elements(*self.TOAST))
            except StaleElementReferenceException:
                return False
        try:
            WebDriverWait(self.driver, timeout).until(has_toast)
            return True
        except TimeoutException:
            return False

    # ---------- validation ----------
    def error_of(self, input_locator, timeout=8):
        """Trả về text lỗi hiển thị dưới ô input (None nếu ô không bị lỗi)."""
        try:
            inp = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(input_locator))
            WebDriverWait(self.driver, timeout).until(
                lambda d: "oxd-input--error" in (inp.get_attribute("class") or ""))
        except (TimeoutException, StaleElementReferenceException):
            return None
        err = inp.find_element(
            By.XPATH, "./following::span[contains(@class,'oxd-input-field-error-message')][1]")
        return err.text.strip()

    # ---------- autocomplete / dropdown ----------
    def autocomplete_select(self, input_locator, text, pick_contains=None, timeout=8):
        """Gõ vào ô autocomplete và chọn gợi ý. Trả về text đã chọn, hoặc None nếu
        không có gợi ý nào (No Records Found)."""
        el = self.visible(input_locator)
        self.clear_and_type(el, text)

        def ready(d):
            opts = d.find_elements(*self.LISTBOX_OPTIONS)
            if not opts:
                return False
            first = opts[0].text.strip()
            if not first or "searching" in first.lower():
                return False
            return True

        try:
            WebDriverWait(self.driver, timeout).until(ready)
        except TimeoutException:
            return None

        for _ in range(3):  # option có thể bị render lại -> thử lại khi stale
            try:
                opts = self.driver.find_elements(*self.LISTBOX_OPTIONS)
                if not opts or opts[0].text.strip().lower() == "no records found":
                    return None
                chosen = opts[0]
                if pick_contains:
                    for o in opts:
                        if pick_contains.lower() in o.text.lower():
                            chosen = o
                            break
                chosen_text = chosen.text.strip()
                chosen.click()
                return chosen_text
            except StaleElementReferenceException:
                continue
        return None

    @staticmethod
    def _select_box(label):
        return (By.XPATH,
                f"//label[starts-with(normalize-space(.),'{label}')]"
                f"/ancestor::div[contains(concat(' ',normalize-space(@class),' '),' oxd-input-group ')][1]"
                f"//div[contains(@class,'oxd-select-text')]")

    def select_dropdown(self, label, option_text):
        self.click(self._select_box(label))
        option = (By.XPATH, f"//div[@role='listbox']//span[normalize-space()='{option_text}']")
        try:
            self.click(option)
        except TimeoutException:
            raise AssertionError(f"Không có option '{option_text}' trong dropdown '{label}'")

    def select_dropdown_first(self, label):
        """Chọn option đầu tiên (bỏ qua '-- Select --') của dropdown."""
        self.click(self._select_box(label))
        self.click((By.XPATH,
                    "//div[@role='listbox']//div[@role='option']"
                    "[not(contains(.,'-- Select --'))]"))

    def selected_dropdown_text(self, label):
        box = self.visible(self._select_box(label))
        return box.text.strip()
