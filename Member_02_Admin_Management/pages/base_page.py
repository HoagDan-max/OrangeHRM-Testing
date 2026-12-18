from selenium.common.exceptions import ElementClickInterceptedException, StaleElementReferenceException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def label_group(label):
    return (
        f"//label[normalize-space()='{label}']"
        "/ancestor::div[contains(concat(' ', normalize-space(@class), ' '), ' oxd-input-group ')][1]"
    )


class BasePage:
    LOADER = (By.CSS_SELECTOR, ".oxd-form-loader, .oxd-loading-spinner, .oxd-table-loader")
    ROWS = (By.CSS_SELECTOR, ".oxd-table-body .oxd-table-card")
    RECORD_COUNT = (By.XPATH, "//span[contains(normalize-space(), 'Record') and contains(normalize-space(), 'Found')]")

    def __init__(self, driver, config):
        self.driver = driver
        self.base_url = config["base_url"]
        self.wait = WebDriverWait(driver, config["explicit_wait"], ignored_exceptions=(StaleElementReferenceException,))

    def open(self, path):
        self.driver.get(f"{self.base_url}/web/index.php/{path}")

    def ready(self):
        self.wait.until(lambda driver: not any(element.is_displayed() for element in driver.find_elements(*self.LOADER)))

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator), f"Not visible: {locator}")

    def click(self, locator):
        self.ready()

        def click_when_ready(driver):
            element = EC.element_to_be_clickable(locator)(driver)
            if not element:
                return False
            try:
                element.click()
            except ElementClickInterceptedException:
                return False
            return element

        return self.wait.until(click_when_ready, f"Not clickable: {locator}")

    def button(self, text):
        self.click((By.XPATH, f"//button[normalize-space()='{text}']"))

    def replace(self, locator, text):
        element = self.click(locator)
        element.send_keys(Keys.CONTROL + "a", Keys.BACKSPACE)
        if text:
            element.send_keys(text)

    def field(self, label):
        return By.XPATH, f"{label_group(label)}//input"

    def field_error(self, label):
        locator = By.XPATH, f"{label_group(label)}//*[contains(@class,'oxd-input-field-error-message')]"
        return self.visible(locator).text

    def wait_for_field_error(self, label, expected):
        locator = By.XPATH, f"{label_group(label)}//*[contains(@class,'oxd-input-field-error-message')]"
        observed = []

        def expected_error(driver):
            observed[:] = [element.text for element in driver.find_elements(*locator) if element.is_displayed()]
            return any(expected.casefold() in message.casefold() for message in observed)

        try:
            self.wait.until(expected_error)
        except TimeoutException as error:
            raise AssertionError(f"{label}: expected {expected!r} in the validation message, got {observed!r}") from error

    def dropdown(self, label, option):
        self.click((By.XPATH, f"{label_group(label)}//*[contains(@class,'oxd-select-text-input')]"))
        self.click((By.XPATH, f"//*[@role='listbox']//*[@role='option'][normalize-space()='{option}']"))

    def wait_for_list(self, path):
        self.wait.until(EC.url_matches(rf"/{path}/?(?:[?#].*)?$"))
        self.visible(self.RECORD_COUNT)
        self.ready()

    def rows(self):
        return self.driver.find_elements(*self.ROWS)

    def cells(self, row):
        return [cell.text.strip() for cell in row.find_elements(By.CSS_SELECTOR, '[role="cell"]')]

    def matching_rows(self, key):
        return [row for row in self.rows() if self.cells(row)[1:2] == [key]]

    def row_action(self, row, icon):
        row.find_element(By.XPATH, f".//button[.//i[contains(@class,'bi-{icon}')]]").click()

    def delete_row(self, row):
        key = self.cells(row)[1]
        self.row_action(row, "trash")
        self.button("Yes, Delete")
        self.wait.until(EC.staleness_of(row))
        self.visible(self.RECORD_COUNT)
        self.ready()
        assert not self.matching_rows(key), f"Record {key!r} is still visible after deletion"
