from pathlib import Path
from datetime import datetime
import time

from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException


ROOT_DIR = Path(__file__).resolve().parent.parent
SCREENSHOT_DIR = ROOT_DIR / "screenshots"


def wait_for_page_ready(driver, timeout=15):
    try:
        wait = WebDriverWait(driver, timeout)

        # Wait for the main document to load
        wait.until(
            lambda d: d.execute_script(
                "return document.readyState"
            ) == "complete"
        )

        # Wait for loading indicators to disappear
        wait.until(
            lambda d: not any(
                element.is_displayed()
                for element in d.find_elements(
                    "css selector",
                    ".oxd-loading-spinner, "
                    ".oxd-form-loader, "
                    ".oxd-table-loader"
                )
            )
        )

    except TimeoutException:
        print("Warning: Page is still loading.")

    # Allow the interface to finish rendering
    time.sleep(2)


def take_screenshot(driver, test_name, status="PASS"):
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

    # Wait before capturing successful test results
    if status.upper() in ("PASS", "PASSED"):
        wait_for_page_ready(driver)

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    file_name = f"{test_name}_{status}_{timestamp}.png"

    file_path = SCREENSHOT_DIR / file_name

    if not driver.save_screenshot(str(file_path)):
        raise RuntimeError("Could not save screenshot")

    return str(file_path)