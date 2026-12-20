import os
import re
import sys
import unittest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config import settings
from pages.login_page import LoginPage


def create_driver():
    opts = Options()
    opts.add_argument("--disable-notifications")
    opts.add_argument("--disable-infobars")
    if settings.HEADLESS:
        opts.add_argument("--headless=new")
        opts.add_argument("--window-size=1920,1080")
    try:  # giống file mẫu: dùng webdriver_manager nếu có
        from selenium.webdriver.chrome.service import Service
        from webdriver_manager.chrome import ChromeDriverManager
        drv = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opts)
    except ImportError:  # không có -> Selenium Manager tự tìm driver
        drv = webdriver.Chrome(options=opts)
    if not settings.HEADLESS:
        drv.maximize_window()
    return drv


class BaseTest(unittest.TestCase):
    """Mỗi test: mở Chrome mới -> đăng nhập Admin -> chạy -> đóng Chrome."""

    def setUp(self):
        os.makedirs(settings.SCREENSHOT_DIR, exist_ok=True)
        self.driver = create_driver()
        LoginPage(self.driver).login_as_admin()

    def screenshot(self, name):
        self.driver.save_screenshot(os.path.join(settings.SCREENSHOT_DIR, f"{name}.png"))

    def _failed(self):
        try:
            result = self._outcome.result
            return any(t is self for t, _ in result.failures + result.errors)
        except Exception:
            return False

    def tearDown(self):
        if self._failed():
            safe = re.sub(r"[^A-Za-z0-9_.-]", "_", self._testMethodName)
            self.screenshot(f"FAILED_{safe}")
        self.driver.quit()


def run_with_html_report(report_name, report_title):
    import HtmlTestRunner
    unittest.main(
        testRunner=HtmlTestRunner.HTMLTestRunner(
            output=settings.REPORT_DIR, report_name=report_name, report_title=report_title),
        verbosity=2,
    )
