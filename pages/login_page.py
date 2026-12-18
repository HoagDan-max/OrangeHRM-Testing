from selenium.webdriver.common.by import By
import time

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        
        #Khai báo Locators (Địa chỉ các phần tử)
        self.username_input = (By.NAME, "username")
        self.password_input = (By.NAME, "password")
        self.login_btn = (By.XPATH, "//button[@type='submit']")
        self.error_message_class = (By.CLASS_NAME, "oxd-input-field-error-message")

    #Các hành động tương tác (Actions)
    def enter_username(self, username):
        box = self.driver.find_element(*self.username_input)
        box.clear()
        if username:
            box.send_keys(username)

    def enter_password(self, password):
        box = self.driver.find_element(*self.password_input)
        box.clear()
        if password:
            box.send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.login_btn).click()

    def login_to_system(self, username, password):
        self.enter_username(username)
        time.sleep(2)
        self.enter_password(password)
        time.sleep(2)
        self.click_login()
        time.sleep(2)