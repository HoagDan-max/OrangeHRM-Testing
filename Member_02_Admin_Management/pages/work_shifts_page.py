from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class WorkShiftsPage(BasePage):
    LIST = "admin/workShift"
    ADD_TITLE = (By.XPATH, "//h6[normalize-space()='Add Work Shift']")
    NEXT_PAGE = (By.XPATH, "//nav[contains(@class,'oxd-pagination')]//button[.//i[contains(@class,'bi-chevron-right')]]")

    def open_list(self):
        self.open(self.LIST)
        self.wait_for_list(self.LIST)

    def open_add(self):
        self.open_list()
        self.button("Add")
        self.visible(self.ADD_TITLE)

    def fill_shift(self, name, start, end):
        self.replace(self.field("Shift Name"), name)
        self.replace(self.field("From"), start)
        self.replace(self.field("To"), end)

    def create(self, name, start, end):
        self.open_add()
        self.fill_shift(name, start, end)
        self.button("Save")
        self.wait_for_list(self.LIST)

    def find_shift(self, name):
        self.open_list()
        while True:
            matches = self.matching_rows(name)
            if matches:
                return matches[0]
            next_buttons = self.driver.find_elements(*self.NEXT_PAGE)
            if not next_buttons or not next_buttons[0].is_enabled():
                return None
            previous_row = self.rows()[0]
            next_buttons[0].click()
            self.wait.until(EC.staleness_of(previous_row))
            self.wait_for_list(self.LIST)

    def delete_if_present(self, name):
        row = self.find_shift(name)
        if row is not None:
            self.delete_row(row)
