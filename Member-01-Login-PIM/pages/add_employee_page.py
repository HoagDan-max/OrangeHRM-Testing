from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage


class AddEmployeePage(BasePage):

    # Locators
    ADD_EMPLOYEE_TITLE = (
        By.XPATH,
        "//h6[normalize-space()='Add Employee']"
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

    SAVE_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Save']"
    )

    CANCEL_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Cancel']"
    )

    REQUIRED_MESSAGES = (
        By.XPATH,
        "//span[normalize-space()='Required']"
    )

    VALIDATION_MESSAGES = (
        By.CSS_SELECTOR,
        ".oxd-input-field-error-message"
    )

    # Actions
    def is_add_employee_page_displayed(self):
        return self.is_visible(
            self.ADD_EMPLOYEE_TITLE
        )

    def wait_for_add_employee_page(self):
        self.wait_visible(
            self.ADD_EMPLOYEE_TITLE
        )

    def enter_first_name(self, first_name):
        element = self.wait_visible(self.FIRST_NAME_INPUT)
        element.clear()
        element.send_keys(first_name)

    def enter_middle_name(self, middle_name):
        element = self.wait_visible(self.MIDDLE_NAME_INPUT)
        element.clear()
        element.send_keys(middle_name)

    def enter_last_name(self, last_name):
        element = self.wait_visible(self.LAST_NAME_INPUT)
        element.clear()
        element.send_keys(last_name)

    def enter_employee_id(self, employee_id):
        self.wait_for_loading()

        element = self.wait_visible(self.EMPLOYEE_ID_INPUT)

        element.click()
        element.send_keys(Keys.CONTROL + "a")
        element.send_keys(Keys.BACKSPACE)

        element.send_keys(str(employee_id))

        self.wait.until(
            lambda driver: self.get_employee_id() == str(employee_id)
        )

    def get_employee_id(self):
        return self.wait_visible(
            self.EMPLOYEE_ID_INPUT
        ).get_attribute("value")

    def fill_employee_form(
        self,
        first_name,
        middle_name,
        last_name,
        employee_id=None
    ):
        self.enter_first_name(first_name)
        self.enter_middle_name(middle_name)
        self.enter_last_name(last_name)

        if employee_id is not None:
            self.enter_employee_id(employee_id)

    def click_save(self):
        self.click(self.SAVE_BUTTON)

    def click_cancel(self):
        self.click(self.CANCEL_BUTTON)

    def get_required_messages(self):
        elements = self.find_all(
            self.REQUIRED_MESSAGES
        )

        return [element.text for element in elements]

    def get_validation_messages(self):
        elements = self.find_all(
            self.VALIDATION_MESSAGES
        )

        return [element.text for element in elements]