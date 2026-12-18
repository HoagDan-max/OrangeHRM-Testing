from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


from selenium.common.exceptions import (
    TimeoutException,
    StaleElementReferenceException
)

class PIMPage(BasePage):

    # Locators
    PIM_TITLE = (
        By.XPATH,
        "//h6[normalize-space()='PIM']"
    )

    EMPLOYEE_LIST_TAB = (
        By.XPATH,
        "//a[normalize-space()='Employee List']"
    )

    ADD_EMPLOYEE_TAB = (
        By.XPATH,
        "//a[normalize-space()='Add Employee']"
    )

    EMPLOYEE_INFORMATION_TITLE = (
        By.XPATH,
        "//h5[normalize-space()='Employee Information']"
    )

    ADD_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Add']"
    )

    EMPLOYEE_ID_INPUT = (
        By.XPATH,
        "//label[normalize-space()='Employee Id']"
        "/../following-sibling::div/input"
    )

    EMPLOYEE_NAME_INPUT = (
        By.XPATH,
        "//label[normalize-space()='Employee Name']"
        "/../following-sibling::div//input"
    )

    EMPLOYEE_NAME_SUGGESTIONS = (
        By.CSS_SELECTOR,
        ".oxd-autocomplete-dropdown .oxd-autocomplete-option"
    )

    SEARCH_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Search']"
    )

    RESET_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Reset']"
    )

    EMPLOYEE_TABLE = (
        By.CSS_SELECTOR,
        ".oxd-table"
    )

    EMPLOYEE_ROWS = (
        By.CSS_SELECTOR,
        ".oxd-table-body .oxd-table-card"
    )

    NO_RECORDS_FOUND = (
        By.XPATH,
        "//span[normalize-space()='No Records Found']"
    )

    DELETE_BUTTON_IN_ROW = (
        By.CSS_SELECTOR,
        "button:has(i.bi-trash)"
    )

    DELETE_DIALOG_TITLE = (
        By.XPATH,
        "//p[normalize-space()='Are you Sure?']"
    )

    DELETE_DIALOG_MESSAGE = (
        By.XPATH,
        "//*[normalize-space()='The selected record will be permanently deleted. Are you sure you want to continue?']"
    )

    CONFIRM_DELETE_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Yes, Delete']"
    )

    DELETE_SUCCESS_MESSAGE = (
        By.CSS_SELECTOR,
        ".oxd-toast--success"
    )

    EMPLOYEE_ROW_CHECKBOX = (
        By.CSS_SELECTOR,
        "input[type='checkbox']"
    )

    EMPLOYEE_ROW_CHECKBOX_LABEL = (
        By.CSS_SELECTOR,
        ".oxd-checkbox-wrapper label"
    )

    DELETE_SELECTED_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Delete Selected']"
    )

    RECORDS_SELECTED = (
        By.XPATH,
        "//span[contains(normalize-space(), 'Records Selected')]"
    )

    # Navigation actions
    def is_pim_page_displayed(self):
        return self.is_visible(self.PIM_TITLE)

    def wait_for_pim_page(self):
        self.wait_visible(self.PIM_TITLE)

    def is_employee_list_displayed(self):
        return self.is_visible(
            self.EMPLOYEE_INFORMATION_TITLE
        )

    def wait_for_employee_list(self):
        self.wait_visible(
            self.EMPLOYEE_INFORMATION_TITLE
        )

    def click_employee_list(self):
        self.click(self.EMPLOYEE_LIST_TAB)

    def click_add_employee_tab(self):
        self.click(self.ADD_EMPLOYEE_TAB)

    def click_add_button(self):
        self.click(self.ADD_BUTTON)

    # Search actions
    def enter_employee_id(self, employee_id):
        self.wait_for_loading()

        element = self.wait_visible(
            self.EMPLOYEE_ID_INPUT
        )

        element.click()
        element.send_keys(Keys.CONTROL + "a")
        element.send_keys(Keys.BACKSPACE)
        element.send_keys(str(employee_id))

        self.wait.until(
            lambda driver: driver.find_element(
                *self.EMPLOYEE_ID_INPUT
            ).get_attribute("value") == str(employee_id)
        )

    def click_search(self):
        self.click(self.SEARCH_BUTTON)

    def click_reset(self):
        self.click(self.RESET_BUTTON)

    def search_employee_by_id(self, employee_id):

        self.wait_for_employee_table()

        self.enter_employee_id(employee_id)

        element = self.wait_visible(
            self.EMPLOYEE_ID_INPUT
        )

        element.send_keys(Keys.TAB)

        self.wait.until(
            lambda driver: driver.find_element(
                *self.EMPLOYEE_ID_INPUT
            ).get_attribute("value") == str(employee_id)
        )

        print(f"Employee ID input: {employee_id}")

        self.wait_for_loading()

        self.wait.until(
            EC.invisibility_of_element_located(
                (By.CSS_SELECTOR, ".oxd-table-loader")
            )
        )

        self.click_search()

        print("Search button clicked.")

        self.wait_for_employee_table()

    # Search by employee name
    def enter_employee_name(self, employee_name):
        self.wait_for_loading()

        element = self.wait_visible(
            self.EMPLOYEE_NAME_INPUT
        )

        element.click()
        element.send_keys(Keys.CONTROL + "a")
        element.send_keys(Keys.BACKSPACE)
        element.send_keys(employee_name)

        self.wait.until(
            lambda driver: driver.find_element(
                *self.EMPLOYEE_NAME_INPUT
            ).get_attribute("value") == employee_name
        )

    def wait_for_employee_suggestions(self):
        return self.wait.until(
            EC.visibility_of_any_elements_located(
                self.EMPLOYEE_NAME_SUGGESTIONS
            )
        )

    def select_employee_suggestion(self, employee_name):
        expected_name = " ".join(
            employee_name.split()
        ).lower()

        def find_matching_suggestion(driver):
            suggestions = driver.find_elements(
                *self.EMPLOYEE_NAME_SUGGESTIONS
            )

            for suggestion in suggestions:
                actual_name = " ".join(
                    suggestion.text.split()
                ).lower()

                if (
                    actual_name == expected_name
                    and suggestion.is_displayed()
                    and suggestion.is_enabled()
                ):
                    return suggestion

            return False

        suggestion = self.wait.until(
            find_matching_suggestion
        )

        print(f"Selected suggestion: {suggestion.text}")

        suggestion.click()

    def search_employee_by_name(self, employee_name):
        self.wait_for_employee_table()

        self.enter_employee_name(employee_name)

        self.wait_for_employee_suggestions()

        self.select_employee_suggestion(employee_name)

        self.wait_for_loading()

        self.click_search()

        print("Search button clicked.")

        self.wait_for_loading()

    # Search result verification
    def wait_for_employee_table(self):
        self.wait_for_loading()

        self.wait.until(
            EC.invisibility_of_element_located(
                (By.CSS_SELECTOR, ".oxd-table-loader")
            )
        )

        self.wait_visible(self.EMPLOYEE_TABLE)

        self.wait.until(
            lambda driver: (
                len(driver.find_elements(*self.EMPLOYEE_ROWS)) > 0
                or any(
                    element.is_displayed()
                    for element in driver.find_elements(
                        *self.NO_RECORDS_FOUND
                    )
                )
            )
        )

        self.wait_for_loading()

        self.wait.until(
            EC.invisibility_of_element_located(
                (By.CSS_SELECTOR, ".oxd-table-loader")
            )
        )

    def get_employee_rows(self):
        return self.driver.find_elements(
            *self.EMPLOYEE_ROWS
        )

    def get_employee_count(self):
        return len(self.get_employee_rows())

    def is_no_records_found(self):
        return self.is_visible(
            self.NO_RECORDS_FOUND
        )

    def wait_for_no_records(self):
        self.wait.until(
            EC.visibility_of_element_located(
                self.NO_RECORDS_FOUND
            )
        )

        self.wait_for_loading()

        self.wait.until(
            lambda driver: self.get_employee_count() == 0
        )

    def get_employee_ids(self):
        rows = self.get_employee_rows()

        employee_ids = []

        for row in rows:
            cells = row.find_elements(
                By.CSS_SELECTOR,
                ".oxd-table-cell"
            )

            if len(cells) >= 2:
                employee_ids.append(
                    cells[1].text.strip()
                )

        return employee_ids

    def wait_for_employee_id_result(self, employee_id):

        expected_id = str(employee_id)

        def check_employee_result(driver):
            try:
                actual_ids = self.get_employee_ids()

                return actual_ids == [expected_id]

            except StaleElementReferenceException:
                return False

        try:
            self.wait.until(check_employee_result)

            self.wait_for_loading()

            self.wait.until(check_employee_result)

        except TimeoutException:

            print(f"Expected Employee ID: {expected_id}")

            try:
                print(
                    f"Actual Employee IDs: "
                    f"{self.get_employee_ids()}"
                )

                print(
                    f"Actual row count: "
                    f"{self.get_employee_count()}"
                )

            except StaleElementReferenceException:
                print("Employee table is still updating.")

            raise

    def get_employee_names(self):
        rows = self.get_employee_rows()

        employee_names = []

        for row in rows:
            cells = row.find_elements(
                By.CSS_SELECTOR,
                ".oxd-table-cell"
            )

            if len(cells) >= 4:
                first_middle_name = cells[2].text.strip()
                last_name = cells[3].text.strip()

                full_name = " ".join(
                    f"{first_middle_name} {last_name}".split()
                )

                employee_names.append(full_name)

        return employee_names

    def wait_for_no_employee_suggestions(self):
        locator = (
            By.XPATH,
            "//div[contains(@class,'oxd-autocomplete-dropdown')]"
            "//*[normalize-space()='No Records Found']"
        )

        return self.wait_visible(locator).text

    def get_employee_name_input(self):
        return self.wait_visible(
            self.EMPLOYEE_NAME_INPUT
        ).get_attribute("value")

    def wait_for_employee_name_validation(self):
        locator = (
            By.XPATH,
            "//label[normalize-space()='Employee Name']"
            "/ancestor::div[contains(@class,'oxd-input-group')]"
            "//span[contains(@class,'oxd-input-field-error-message')]"
        )

        return self.wait_visible(locator).text
    def search_employee_by_name_and_id(
        self, employee_name, employee_id
    ):
        self.wait_for_employee_table()

        # Enter and select employee name
        self.enter_employee_name(employee_name)

        self.wait_for_employee_suggestions()

        self.select_employee_suggestion(employee_name)

        # Enter Employee ID
        self.enter_employee_id(employee_id)

        element = self.wait_visible(
            self.EMPLOYEE_ID_INPUT
        )

        element.send_keys(Keys.TAB)

        print(
            f"Employee Name input: "
            f"{self.get_employee_name_input()}"
        )

        print(
            f"Employee ID input: "
            f"{element.get_attribute('value')}"
        )

        # Execute search
        self.wait_for_loading()

        self.click_search()

        print("Search button clicked.")

        self.wait_for_loading()

    def open_employee_by_id(self, employee_id):

        self.wait_for_employee_id_result(employee_id)
        self.wait_for_loading()

        def find_and_click_employee(driver):

            try:
                rows = driver.find_elements(
                    *self.EMPLOYEE_ROWS
                )

                for row in rows:

                    cells = row.find_elements(
                        By.CSS_SELECTOR,
                        ".oxd-table-cell"
                    )

                    if len(cells) >= 2:

                        actual_id = cells[1].text.strip()

                        if actual_id == str(employee_id):

                            if (
                                cells[1].is_displayed()
                                and cells[1].is_enabled()
                            ):
                                cells[1].click()
                                return True

                return False

            except StaleElementReferenceException:
                return False

        self.wait.until(find_and_click_employee)

        print(f"Opened employee with ID: {employee_id}")

    def click_delete_employee_by_id(self, employee_id):

        self.wait_for_employee_id_result(employee_id)
        self.wait_for_loading()

        def find_and_click_delete(driver):

            try:
                rows = driver.find_elements(
                    *self.EMPLOYEE_ROWS
                )

                for row in rows:

                    cells = row.find_elements(
                        By.CSS_SELECTOR,
                        ".oxd-table-cell"
                    )

                    if len(cells) < 2:
                        continue

                    actual_id = cells[1].text.strip()

                    if actual_id != str(employee_id):
                        continue

                    delete_buttons = row.find_elements(
                        *self.DELETE_BUTTON_IN_ROW
                    )

                    for button in delete_buttons:

                        if (
                            button.is_displayed()
                            and button.is_enabled()
                        ):
                            button.click()
                            return True

                return False

            except StaleElementReferenceException:
                return False

        self.wait.until(find_and_click_delete)

        print(
            f"Delete button clicked for Employee ID: "
            f"{employee_id}"
        )

    def wait_for_delete_dialog(self):
        self.wait_visible(self.DELETE_DIALOG_TITLE)

    def get_delete_dialog_title(self):
        return self.get_text(self.DELETE_DIALOG_TITLE)

    def get_delete_dialog_message(self):
        return self.get_text(self.DELETE_DIALOG_MESSAGE)

    def is_delete_dialog_displayed(self):
        return self.is_visible(self.DELETE_DIALOG_TITLE)

    def confirm_delete_employee(self):
        self.click(self.CONFIRM_DELETE_BUTTON)

    def wait_for_delete_dialog_closed(self):
        self.wait_invisible(self.DELETE_DIALOG_TITLE)

    def get_delete_success_message(self):
        return self.get_text(self.DELETE_SUCCESS_MESSAGE)

    def search_employee_by_partial_name(self, employee_name):

        self.wait_for_employee_table()

        self.enter_employee_name(employee_name)

        self.wait_for_employee_suggestions()

        # Close autocomplete without selecting one employee
        element = self.wait_visible(
            self.EMPLOYEE_NAME_INPUT
        )

        element.send_keys(Keys.TAB)

        self.wait.until(
            EC.invisibility_of_element_located(
                (
                    By.CSS_SELECTOR,
                    ".oxd-autocomplete-dropdown"
                )
            )
        )

        print(
            f"Employee Name input: "
            f"{self.get_employee_name_input()}"
        )

        self.click_search()

        print("Search button clicked.")

        self.wait_for_loading()

    def wait_for_employee_ids_result(self, employee_ids):

        expected_ids = sorted(
            str(employee_id)
            for employee_id in employee_ids
        )

        def matching_results(driver):

            try:
                actual_ids = sorted(
                    self.get_employee_ids()
                )

                return actual_ids == expected_ids

            except StaleElementReferenceException:
                return False

        self.wait.until(matching_results)

        self.wait_for_loading()

    def select_employee_by_id(self, employee_id):

        self.wait_for_loading()

        def select_matching_employee(driver):

            try:
                rows = driver.find_elements(
                    *self.EMPLOYEE_ROWS
                )

                for row in rows:

                    cells = row.find_elements(
                        By.CSS_SELECTOR,
                        ".oxd-table-cell"
                    )

                    if len(cells) < 2:
                        continue

                    actual_id = cells[1].text.strip()

                    if actual_id != str(employee_id):
                        continue

                    checkbox = row.find_element(
                        *self.EMPLOYEE_ROW_CHECKBOX
                    )

                    if checkbox.is_selected():
                        return True

                    checkbox_label = row.find_element(
                        *self.EMPLOYEE_ROW_CHECKBOX_LABEL
                    )

                    if checkbox_label.is_displayed():

                        checkbox_label.click()

                        return checkbox.is_selected()

                return False

            except StaleElementReferenceException:
                return False

        self.wait.until(select_matching_employee)

        print(f"Selected Employee ID: {employee_id}")

    def get_selected_employee_ids(self):

        selected_ids = []

        rows = self.get_employee_rows()

        for row in rows:

            cells = row.find_elements(
                By.CSS_SELECTOR,
                ".oxd-table-cell"
            )

            if len(cells) < 2:
                continue

            checkbox = row.find_element(
                *self.EMPLOYEE_ROW_CHECKBOX
            )

            if checkbox.is_selected():

                selected_ids.append(
                    cells[1].text.strip()
                )

        return selected_ids

    def wait_for_selected_employee_ids(self, employee_ids):

        expected_ids = sorted(
            str(employee_id)
            for employee_id in employee_ids
        )

        def matching_selection(driver):

            try:
                return sorted(
                    self.get_selected_employee_ids()
                ) == expected_ids

            except StaleElementReferenceException:
                return False

        self.wait.until(matching_selection)

    def get_records_selected_message(self):

        return self.get_text(
            self.RECORDS_SELECTED
        )

    def click_delete_selected(self):

        self.click(self.DELETE_SELECTED_BUTTON)

        print("Delete Selected button clicked.")