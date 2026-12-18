from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class UsersPage(BasePage):
    LIST = "admin/viewSystemUsers"
    ADD_TITLE = (By.XPATH, "//h6[normalize-space()='Add User']")
    EDIT_TITLE = (By.XPATH, "//h6[normalize-space()='Edit User']")

    def open_list(self):
        self.open(self.LIST)
        self.wait_for_list(self.LIST)

    def open_add(self):
        self.open_list()
        self.button("Add")
        self.visible(self.ADD_TITLE)

    def fill_user(self, *, employee, username, role, status, password, confirm_password):
        self.dropdown("User Role", role)
        self.dropdown("Status", status)
        self.replace(self.field("Employee Name"), employee)
        self.click((By.XPATH, f"//*[@role='listbox']//*[@role='option'][normalize-space()='{employee}']"))
        self.replace(self.field("Username"), username)
        self.replace(self.field("Password"), password)
        self.replace(self.field("Confirm Password"), confirm_password)

    def create(self, **fields):
        self.open_add()
        self.fill_user(**fields)
        self.button("Save")
        self.wait_for_list(self.LIST)

    def search(self, username):
        self.open_list()
        self.replace(self.field("Username"), username)
        prior_count = self.visible(self.RECORD_COUNT)
        self.button("Search")
        self.wait.until(EC.staleness_of(prior_count))
        self.wait_for_list(self.LIST)
        return self.rows()

    def user_row(self, username):
        self.search(username)
        rows = self.matching_rows(username)
        assert len(rows) == 1, f"Expected one user named {username!r}, found {len(rows)}"
        return rows[0]

    def disable(self, username):
        self.row_action(self.user_row(username), "pencil")
        self.visible(self.EDIT_TITLE)
        self.dropdown("Status", "Disabled")
        self.button("Save")
        self.wait_for_list(self.LIST)

    def delete_if_present(self, username):
        self.search(username)
        rows = self.matching_rows(username)
        if rows:
            assert len(rows) == 1, f"Multiple users named {username!r}"
            self.delete_row(rows[0])
