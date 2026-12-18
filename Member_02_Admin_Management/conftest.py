import base64
from datetime import datetime
import json
import os
from pathlib import Path
import re
from uuid import uuid4

from dotenv import load_dotenv
import pytest
from pytest_html import extras
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from pages.login_page import LoginPage
from pages.users_page import UsersPage
from pages.work_shifts_page import WorkShiftsPage


ROOT = Path(__file__).resolve().parent
CASE_ID = re.compile(r"\[(UM\d{2}|WS\d{2})\]")
load_dotenv(ROOT / ".env")


@pytest.fixture(scope="session")
def config():
    return {
        "base_url": os.getenv("BASE_URL", "https://opensource-demo.orangehrmlive.com").rstrip("/"),
        "username": os.getenv("ORANGEHRM_USERNAME", "Admin"),
        "password": os.getenv("ORANGEHRM_PASSWORD", "admin123"),
        "test_employee": os.getenv("ORANGEHRM_TEST_EMPLOYEE", "John David Doe"),
        "headless": os.getenv("HEADLESS", "true").lower() == "true",
        "explicit_wait": int(os.getenv("EXPLICIT_WAIT", "20")),
    }


@pytest.fixture(scope="session")
def admin_data():
    return json.loads((ROOT / "test_data" / "admin_data.json").read_text(encoding="utf-8"))


@pytest.fixture(scope="session")
def driver(config):
    options = webdriver.ChromeOptions()
    if config["headless"]:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-notifications")
    if binary := os.getenv("CHROME_BINARY"):
        options.binary_location = binary
    service = Service(executable_path=os.getenv("CHROMEDRIVER"))
    browser = webdriver.Chrome(service=service, options=options)
    browser.set_page_load_timeout(45)
    try:
        yield browser
    finally:
        browser.quit()


@pytest.fixture(scope="session")
def admin_session(driver, config):
    LoginPage(driver, config).login(config["username"], config["password"])
    return driver


@pytest.fixture
def users(admin_session, config):
    return UsersPage(admin_session, config)


@pytest.fixture
def shifts(admin_session, config):
    return WorkShiftsPage(admin_session, config)


@pytest.fixture
def user_input(config, users, admin_data, request):
    def make_user():
        username = f"huyauto_{uuid4().hex[:8]}"
        request.addfinalizer(lambda: users.delete_if_present(username))
        data = admin_data["user"]
        return {
            "employee": config["test_employee"],
            "username": username,
            "role": data["role"],
            "status": data["status"],
            "password": data["password"],
            "confirm_password": data["password"],
        }

    return make_user


@pytest.fixture
def shift_name(shifts, request):
    def make_name(length=None):
        name = f"HuyAuto {uuid4().hex[:10]}"
        if length is not None:
            name = name.ljust(length, "X")
        request.addfinalizer(lambda: shifts.delete_if_present(name))
        return name

    return make_name


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    if report.when == "call" or report.failed:
        driver = item.funcargs.get("driver")
        if driver is not None:
            case = CASE_ID.search(item.name)
            phase = "" if report.when == "call" else f"_{report.when.upper()}"
            try:
                stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
                html_report = item.config.getoption("htmlpath", default=None)
                folder = ROOT / "screenshots" / (Path(html_report).stem if html_report else "pytest")
                folder.mkdir(parents=True, exist_ok=True)
                evidence = folder / f"{case[1] if case else item.name}{phase}_{report.outcome.upper()}_{stamp}.png"
                png = driver.get_screenshot_as_png()
                evidence.write_bytes(png)
                report.sections.append(("Screenshot", evidence.relative_to(ROOT).as_posix()))
                report.extras = [*getattr(report, "extras", []), extras.png(base64.b64encode(png).decode("ascii"), name="Screenshot Evidence")]
            except Exception as error:
                report.sections.append(("Screenshot error", str(error)))
    return report
