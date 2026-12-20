from selenium.webdriver.common.by import By

from config import settings
from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")
    LOGIN_BTN = (By.XPATH, "//button[@type='submit']")

    def open_login(self):
        self.open(settings.LOGIN_URL)
        self.visible(self.USERNAME)

    def login(self, username=None, password=None):
        self.type_into(self.USERNAME, settings.USERNAME if username is None else username)
        self.type_into(self.PASSWORD, settings.PASSWORD if password is None else password)
        self.click(self.LOGIN_BTN)

    def login_as_admin(self):
        self.open_login()
        self.login()
        self.wait.until(lambda d: "dashboard" in d.current_url)
