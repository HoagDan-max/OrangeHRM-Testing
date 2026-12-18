from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:

    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)

    def find(self, locator):
        return self.wait.until(
            EC.presence_of_element_located(locator)
        )

    def find_all(self, locator):
        return self.wait.until(
            EC.presence_of_all_elements_located(locator)
        )

    def wait_visible(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def wait_clickable(self, locator):
        return self.wait.until(
            EC.element_to_be_clickable(locator)
        )

    def wait_for_loading(self):
        self.wait.until(
            EC.invisibility_of_element_located(
                (By.CSS_SELECTOR, ".oxd-form-loader")
            )
        )

    def click(self, locator):
        self.wait_for_loading()
        self.wait_clickable(locator).click()

    def type_text(self, locator, text):
        element = self.wait_visible(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        return self.wait_visible(locator).text

    def get_attribute(self, locator, attribute):
        return self.find(locator).get_attribute(attribute)

    def is_visible(self, locator):
        try:
            return self.wait_visible(locator).is_displayed()
        except TimeoutException:
            return False

    def wait_url_contains(self, text):
        return self.wait.until(
            EC.url_contains(text)
        )

    def wait_invisible(self, locator):
        return self.wait.until(
            EC.invisibility_of_element_located(locator)
        )

    def get_current_url(self):
        return self.driver.current_url

    def get_title(self):
        return self.driver.title

    def refresh(self):
        self.driver.refresh()

    def take_screenshot(self, file_path):
        return self.driver.save_screenshot(str(file_path))