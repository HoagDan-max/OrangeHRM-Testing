import base64
from pytest_html import extras
from utils.screenshot import take_screenshot
import os
from pathlib import Path

import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


# Load environment configuration
ROOT_DIR = Path(__file__).resolve().parent
load_dotenv(ROOT_DIR / ".env", override=True)


@pytest.fixture(scope="session")
def config():
    return {
        "base_url": os.getenv(
            "BASE_URL",
            "https://opensource-demo.orangehrmlive.com"
        ),
        "username": os.getenv("USERNAME", "Admin"),
        "password": os.getenv("PASSWORD", "admin123"),
        "browser": os.getenv("BROWSER", "chrome"),
        "headless": os.getenv("HEADLESS", "false").lower() == "true",
        "explicit_wait": int(os.getenv("EXPLICIT_WAIT", "15"))
    }


@pytest.fixture(scope="function")
def driver(config):
    if config["browser"].lower() != "chrome":
        raise ValueError("Only Chrome is currently supported")

    options = Options()

    if config["headless"]:
        options.add_argument("--headless=new")

    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-notifications")

    browser = webdriver.Chrome(options=options)

    try:
        browser.set_page_load_timeout(60)
        yield browser
    finally:
        browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        driver = item.funcargs.get("driver")

        if driver is not None:
            status = report.outcome.upper()

            try:
                screenshot_path = take_screenshot(
                    driver,
                    item.name,
                    status
                )

                report.sections.append(
                    ("Screenshot", screenshot_path)
                )

                # Convert screenshot to Base64
                with open(screenshot_path, "rb") as image_file:
                    image_base64 = base64.b64encode(
                        image_file.read()
                    ).decode("utf-8")

                # Embed screenshot into HTML report
                report_extras = getattr(report, "extras", [])

                report_extras.append(
                    extras.png(
                        image_base64,
                        name="Screenshot Evidence"
                    )
                )

                report.extras = report_extras

                print(f"\nScreenshot saved: {screenshot_path}")

            except Exception as error:
                report.sections.append(
                    ("Screenshot error", str(error))
                )
