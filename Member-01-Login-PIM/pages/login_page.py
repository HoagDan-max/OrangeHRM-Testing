
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):

    # Locators
    USERNAME_INPUT = (By.NAME, "username")
    PASSWORD_INPUT = (By.NAME, "password")

    LOGIN_BUTTON = (
        By.CSS_SELECTOR,
        "button[type='submit']"
    )

    LOGIN_TITLE = (
        By.XPATH,
        "//h5[normalize-space()='Login']"
    )

    ERROR_MESSAGE = (
        By.CSS_SELECTOR,
        ".oxd-alert-content-text"
    )

    REQUIRED_MESSAGES = (
        By.XPATH,
        "//span[normalize-space()='Required']"
    )

    FORGOT_PASSWORD_LINK = (
        By.XPATH,
        "//p[normalize-space()='Forgot your password?']"
    )

    # Actions
    def open_login_page(self, base_url):
        self.open(
            f"{base_url.rstrip('/')}/web/index.php/auth/login"
        )

    def enter_username(self, username):
        self.type_text(self.USERNAME_INPUT, username)

    def enter_password(self, password):
        self.type_text(self.PASSWORD_INPUT, password)

    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)

    def get_required_messages(self):
        elements = self.find_all(self.REQUIRED_MESSAGES)
        return [element.text for element in elements]

    def is_login_page_displayed(self):
        return self.is_visible(self.LOGIN_TITLE)

    def click_forgot_password(self):
        self.click(self.FORGOT_PASSWORD_LINK)
