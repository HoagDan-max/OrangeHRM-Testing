from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.common.keys import Keys

class PersonalDetailsPage(BasePage):

    # Locators
    PERSONAL_DETAILS_TITLE = (
        By.XPATH,
        "//h6[normalize-space()='Personal Details']"
    )

    FIRST_NAME_INPUT = (
        By.NAME,
        "firstName"
    )

    MIDDLE_NAME_INPUT = (
        By.NAME,
        "middleName"
    )

    LAST_NAME_INPUT = (
        By.NAME,
        "lastName"
    )

    EMPLOYEE_ID_INPUT = (
        By.XPATH,
        "//label[normalize-space()='Employee Id']"
        "/../following-sibling::div/input"
    )

    EMPLOYEE_NAME = (
        By.CSS_SELECTOR,
        ".orangehrm-edit-employee-name h6"
    )

    SAVE_BUTTON = (
        By.XPATH,
        "(//button[normalize-space()='Save'])[1]"
    )

    SUCCESS_MESSAGE = (
        By.CSS_SELECTOR,
        ".oxd-toast--success"
    )

    VALIDATION_MESSAGES = (
        By.CSS_SELECTOR,
        ".oxd-input-field-error-message"
    )

    FIRST_NAME_ERROR = (
        By.XPATH,
        "//input[@name='firstName']"
        "/ancestor::div[contains(@class,'oxd-input-group')]"
        "//span[contains(@class,'oxd-input-field-error-message')]"
    )

    LAST_NAME_ERROR = (
        By.XPATH,
        "//input[@name='lastName']"
        "/ancestor::div[contains(@class,'oxd-input-group')]"
        "//span[contains(@class,'oxd-input-field-error-message')]"
    )

    # Actions
    def is_personal_details_displayed(self):
        return self.is_visible(
            self.PERSONAL_DETAILS_TITLE
        )

    def wait_for_personal_details(self):
        self.wait_visible(
            self.PERSONAL_DETAILS_TITLE
        )

        self.wait_visible(
            self.FIRST_NAME_INPUT
        )

    def get_first_name(self):
        return self.wait_visible(
            self.FIRST_NAME_INPUT
        ).get_attribute("value")

    def get_middle_name(self):
        return self.wait_visible(
            self.MIDDLE_NAME_INPUT
        ).get_attribute("value")

    def get_last_name(self):
        return self.wait_visible(
            self.LAST_NAME_INPUT
        ).get_attribute("value")

    def get_employee_id(self):
        return self.wait_visible(
            self.EMPLOYEE_ID_INPUT
        ).get_attribute("value")

    def get_employee_name(self):
        return self.get_text(
            self.EMPLOYEE_NAME
        )

    def enter_first_name(self, first_name):
        self.wait_for_loading()

        element = self.wait_visible(
            self.FIRST_NAME_INPUT
        )

        element.click()
        element.send_keys(Keys.CONTROL + "a")
        element.send_keys(Keys.BACKSPACE)

        if first_name:
            element.send_keys(first_name)

        self.wait.until(
            lambda driver: (
                self.get_first_name() == first_name
            )
        )

    def enter_middle_name(self, middle_name):
        self.wait_for_loading()

        element = self.wait_visible(
            self.MIDDLE_NAME_INPUT
        )

        element.click()
        element.send_keys(Keys.CONTROL + "a")
        element.send_keys(Keys.BACKSPACE)

        if middle_name:
            element.send_keys(middle_name)

        self.wait.until(
            lambda driver: (
                self.get_middle_name() == middle_name
            )
        )

    def enter_last_name(self, last_name):
        self.wait_for_loading()

        element = self.wait_visible(
            self.LAST_NAME_INPUT
        )

        element.click()
        element.send_keys(Keys.CONTROL + "a")
        element.send_keys(Keys.BACKSPACE)

        if last_name:
            element.send_keys(last_name)

        self.wait.until(
            lambda driver: (
                self.get_last_name() == last_name
            )
        )

    def update_employee_name(
        self,
        first_name,
        middle_name,
        last_name
    ):
        self.enter_first_name(first_name)
        self.enter_middle_name(middle_name)
        self.enter_last_name(last_name)

    def click_save(self):
        self.click(self.SAVE_BUTTON)

    def get_success_message(self):
        return self.wait_visible(
            self.SUCCESS_MESSAGE
        ).text

    def get_validation_messages(self):
        elements = self.find_all(
            self.VALIDATION_MESSAGES
        )

        return [element.text for element in elements]

    def get_first_name_error(self):
        return self.get_text(self.FIRST_NAME_ERROR)

    def get_last_name_error(self):
        return self.get_text(self.LAST_NAME_ERROR)