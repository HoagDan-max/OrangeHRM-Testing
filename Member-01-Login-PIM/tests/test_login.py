import json
from pathlib import Path

import pytest

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

# Load login test data
ROOT_DIR = Path(__file__).resolve().parent.parent

LOGIN_DATA_PATH = ROOT_DIR / "test_data" / "login_data.json"

with open(LOGIN_DATA_PATH, "r", encoding="utf-8") as file:
    LOGIN_DATA = json.load(file)

@pytest.mark.login
@pytest.mark.smoke
@pytest.mark.positive
@pytest.mark.regression
def test_auto_login_01_valid_credentials(driver, config):

    login_page = LoginPage(
        driver,
        config["explicit_wait"]
    )

    dashboard_page = DashboardPage(
        driver,
        config["explicit_wait"]
    )

    # Step 1: Open login page
    login_page.open_login_page(config["base_url"])

    assert login_page.is_login_page_displayed(), (
        "Login page is not displayed"
    )

    # Step 2: Enter valid credentials and login
    login_page.login(
        config["username"],
        config["password"]
    )

    # Step 3: Wait for dashboard
    dashboard_page.wait_for_dashboard()

    # Step 4: Verify dashboard
    assert dashboard_page.is_dashboard_displayed(), (
        "Dashboard is not displayed"
    )

    assert dashboard_page.get_dashboard_title() == "Dashboard", (
        "Dashboard title is incorrect"
    )

    assert "/dashboard/index" in driver.current_url, (
        "Dashboard URL is incorrect"
    )


# AUTO-LOGIN-02, 03, 04
@pytest.mark.login
@pytest.mark.negative
@pytest.mark.regression
@pytest.mark.parametrize(
    "data_key",
    [
        pytest.param(
            "invalid_username",
            id="AUTO-LOGIN-02"
        ),
        pytest.param(
            "invalid_password",
            id="AUTO-LOGIN-03"
        ),
        pytest.param(
            "invalid_credentials",
            id="AUTO-LOGIN-04"
        )
    ]
)
def test_auto_login_invalid_credentials(
    driver, config, data_key
):
    login_page = LoginPage(
        driver,
        config["explicit_wait"]
    )

    # Step 1: Get test data
    data = LOGIN_DATA[data_key]

    username = data.get(
        "username", config["username"]
    )

    password = data.get(
        "password", config["password"]
    )

    expected_message = data["expected_message"]

    # Step 2: Open login page
    login_page.open_login_page(config["base_url"])

    # Step 3: Enter credentials and login
    login_page.login(username, password)

    # Step 4: Verify error message
    actual_message = login_page.get_error_message()

    assert actual_message == expected_message, (
        f"Expected: {expected_message}, "
        f"Actual: {actual_message}"
    )

    # Step 5: Verify user remains on login page
    assert login_page.is_login_page_displayed(), (
        "User should remain on the login page"
    )


# AUTO-LOGIN-05, 06, 07
@pytest.mark.login
@pytest.mark.negative
@pytest.mark.regression
@pytest.mark.parametrize(
    "data_key, expected_count",
    [
        pytest.param(
            "empty_username",
            1,
            id="AUTO-LOGIN-05"
        ),
        pytest.param(
            "empty_password",
            1,
            id="AUTO-LOGIN-06"
        ),
        pytest.param(
            "empty_credentials",
            2,
            id="AUTO-LOGIN-07"
        )
    ]
)
def test_auto_login_required_fields(
    driver, config, data_key, expected_count
):
    login_page = LoginPage(
        driver,
        config["explicit_wait"]
    )

    # Step 1: Get test data
    data = LOGIN_DATA[data_key]

    username = data.get(
        "username", config["username"]
    )

    password = data.get(
        "password", config["password"]
    )

    expected_message = data["expected_message"]

    # Step 2: Open login page
    login_page.open_login_page(config["base_url"])

    # Step 3: Enter credentials and login
    login_page.login(username, password)

    # Step 4: Verify required messages
    actual_messages = login_page.get_required_messages()

    assert len(actual_messages) == expected_count, (
        f"Expected {expected_count} required messages, "
        f"but found {len(actual_messages)}"
    )

    assert all(
        message == expected_message
        for message in actual_messages
    ), (
        f"Expected: {expected_message}, "
        f"Actual: {actual_messages}"
    )

    # Step 5: Verify user remains on login page
    assert login_page.is_login_page_displayed(), (
        "User should remain on the login page"
    )


@pytest.mark.login
@pytest.mark.positive
@pytest.mark.regression
def test_auto_login_08_successful_logout(driver, config):

    login_page = LoginPage(
        driver,
        config["explicit_wait"]
    )

    dashboard_page = DashboardPage(
        driver,
        config["explicit_wait"]
    )

    # Step 1: Open login page
    login_page.open_login_page(config["base_url"])

    assert login_page.is_login_page_displayed(), (
        "Login page is not displayed"
    )

    # Step 2: Login with valid credentials
    login_page.login(
        config["username"],
        config["password"]
    )

    # Step 3: Verify Dashboard
    dashboard_page.wait_for_dashboard()

    assert dashboard_page.is_dashboard_displayed(), (
        "Login failed: Dashboard is not displayed"
    )

    # Step 4: Logout
    dashboard_page.logout()

    # Step 5: Verify redirection to Login page
    assert login_page.is_login_page_displayed(), (
        "Logout failed: Login page is not displayed"
    )

    assert "/auth/login" in driver.current_url, (
        "Logout failed: Incorrect redirection URL"
    )
