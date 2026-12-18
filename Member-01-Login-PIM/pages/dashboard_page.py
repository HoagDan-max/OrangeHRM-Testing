
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class DashboardPage(BasePage):

    # Locators
    DASHBOARD_TITLE = (
        By.XPATH,
        "//h6[normalize-space()='Dashboard']"
    )

    USER_DROPDOWN = (
        By.CSS_SELECTOR,
        ".oxd-userdropdown-tab"
    )

    LOGOUT_LINK = (
        By.XPATH,
        "//a[normalize-space()='Logout']"
    )

    PIM_MENU = (
        By.XPATH,
        "//span[normalize-space()='PIM']"
    )

    # Actions
    def is_dashboard_displayed(self):
        return self.is_visible(self.DASHBOARD_TITLE)

    def get_dashboard_title(self):
        return self.get_text(self.DASHBOARD_TITLE)

    def wait_for_dashboard(self):
        return self.wait_url_contains(
            "/dashboard/index"
        )

    def click_pim_menu(self):
        self.click(self.PIM_MENU)

    def logout(self):
        self.click(self.USER_DROPDOWN)
        self.click(self.LOGOUT_LINK)
        self.wait_url_contains("/auth/login")
