from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    def login(self, username, password):
        self.open("auth/login")
        self.visible((By.NAME, "username")).send_keys(username)
        self.visible((By.NAME, "password")).send_keys(password)
        self.click((By.CSS_SELECTOR, "button[type='submit']"))
        self.visible((By.XPATH, "//a[normalize-space()='Admin']"))
