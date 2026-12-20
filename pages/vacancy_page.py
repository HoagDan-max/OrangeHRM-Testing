from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from config import settings
from pages.base_page import BasePage


class VacancyPage(BasePage):
    LIST_URL = settings.BASE_URL + "/recruitment/viewJobVacancy"
    ADD_URL = settings.BASE_URL + "/recruitment/addJobVacancy"

    NAME = BasePage.input_by_label("Vacancy Name")
    HIRING_MANAGER = BasePage.input_by_label("Hiring Manager")
    POSITIONS = BasePage.input_by_label("Number of Positions")
    DESCRIPTION = (By.XPATH, "//textarea")
    SAVE_BTN = BasePage.button("Save")

    def open_add_form(self):
        self.open(self.ADD_URL)
        self.visible(self.NAME)
        self.wait_loader_gone()

    def fill_form(self, data):
        if "name" in data:
            self.type_into(self.NAME, data["name"])
        if data.get("job_title"):
            self.select_dropdown("Job Title", data["job_title"])
        if data.get("description"):
            self.type_into(self.DESCRIPTION, data["description"])
        if data.get("hiring_manager_keyword"):
            chosen = self.autocomplete_select(self.HIRING_MANAGER, data["hiring_manager_keyword"])
            assert chosen, f"Không tìm thấy Hiring Manager với từ khóa '{data['hiring_manager_keyword']}'"
        if data.get("positions"):
            self.type_into(self.POSITIONS, data["positions"])

    def click_save(self):
        self.click(self.SAVE_BTN)

    def create_vacancy(self, data):
        self.open_add_form()
        self.fill_form(data)
        self.click_save()

    def wait_saved(self):
        self.wait.until(EC.url_matches(r"(add|edit)JobVacancy/\d+"))
        self.wait_loader_gone()
        self.wait.until(lambda d: self.get_name() != "")

    def get_name(self):
        return (self.visible(self.NAME).get_attribute("value") or "").strip()

    def get_name_error(self):
        return self.error_of(self.NAME)

    def is_still_on_add_form(self):
        import re
        return not re.search(r"(add|edit)JobVacancy/\d+", self.driver.current_url)
