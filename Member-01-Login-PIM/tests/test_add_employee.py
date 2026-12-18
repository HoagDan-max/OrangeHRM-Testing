from selenium.webdriver.common.keys import Keys
import json
from pathlib import Path

import pytest

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.pim_page import PIMPage
from pages.add_employee_page import AddEmployeePage
from pages.personal_details_page import PersonalDetailsPage


# Load employee test data
ROOT_DIR = Path(__file__).resolve().parent.parent

EMPLOYEE_DATA_PATH = (
    ROOT_DIR / "test_data" / "employee_data.json"
)

with open(EMPLOYEE_DATA_PATH, "r", encoding="utf-8") as file:
    EMPLOYEE_DATA = json.load(file)


@pytest.mark.positive
@pytest.mark.regression
def test_auto_pim_01_add_valid_employee(driver, config):

    # Initialize Page Objects
    login_page = LoginPage(
        driver,
        config["explicit_wait"]
    )

    dashboard_page = DashboardPage(
        driver,
        config["explicit_wait"]
    )

    pim_page = PIMPage(
        driver,
        config["explicit_wait"]
    )

    add_employee_page = AddEmployeePage(
        driver,
        config["explicit_wait"]
    )

    personal_details_page = PersonalDetailsPage(
        driver,
        config["explicit_wait"]
    )

    # Load test data
    employee = EMPLOYEE_DATA["valid_employee"]

    # Step 1: Open Login page
    login_page.open_login_page(
        config["base_url"]
    )

    # Step 2: Login
    login_page.login(
        config["username"],
        config["password"]
    )

    # Step 3: Verify Dashboard
    dashboard_page.wait_for_dashboard()

    assert dashboard_page.is_dashboard_displayed(), (
        "Login failed: Dashboard is not displayed"
    )

    # Step 4: Open PIM module
    dashboard_page.click_pim_menu()

    pim_page.wait_for_employee_list()

    # Step 5: Open Add Employee page
    pim_page.click_add_employee_tab()

    add_employee_page.wait_for_add_employee_page()

    assert add_employee_page.is_add_employee_page_displayed(), (
        "Add Employee page is not displayed"
    )

    # Step 6: Fill employee information
    add_employee_page.fill_employee_form(
        first_name=employee["first_name"],
        middle_name=employee["middle_name"],
        last_name=employee["last_name"]
    )

    # Step 7: Get generated Employee ID
    employee_id = add_employee_page.get_employee_id()

    assert employee_id.strip(), (
        "Employee ID is empty"
    )

    print(f"\nEmployee ID: {employee_id}")

    # Step 8: Save employee
    add_employee_page.click_save()

    # Step 9: Verify Personal Details page
    personal_details_page.wait_for_personal_details()

    assert personal_details_page.is_personal_details_displayed(), (
        "Personal Details page is not displayed"
    )

    # Step 10: Wait for saved employee data
    personal_details_page.wait.until(
        lambda driver: (
            personal_details_page.get_first_name()
            == employee["first_name"]
            and personal_details_page.get_last_name()
            == employee["last_name"]
            and personal_details_page.get_employee_id()
            == employee_id
        )
    )

    # Step 11: Verify saved employee information
    assert personal_details_page.get_first_name() == (
        employee["first_name"]
    ), "First Name does not match"

    assert personal_details_page.get_middle_name() == (
        employee["middle_name"]
    ), "Middle Name does not match"

    assert personal_details_page.get_last_name() == (
        employee["last_name"]
    ), "Last Name does not match"

    assert personal_details_page.get_employee_id() == (
        employee_id
    ), "Employee ID does not match"

    print("\nEmployee created successfully!")

    print(
        f"Employee Name: "
        f"{employee['first_name']} "
        f"{employee['middle_name']} "
        f"{employee['last_name']}"
    )

    print(f"Verified Employee ID: {employee_id}")

@pytest.mark.positive
@pytest.mark.regression
def test_auto_pim_02_add_employee_without_middle_name(driver, config):

    # Initialize Page Objects
    login_page = LoginPage(
        driver,
        config["explicit_wait"]
    )

    dashboard_page = DashboardPage(
        driver,
        config["explicit_wait"]
    )

    pim_page = PIMPage(
        driver,
        config["explicit_wait"]
    )

    add_employee_page = AddEmployeePage(
        driver,
        config["explicit_wait"]
    )

    personal_details_page = PersonalDetailsPage(
        driver,
        config["explicit_wait"]
    )

    # Load test data
    employee = EMPLOYEE_DATA["without_middle_name"]

    # Step 1: Open Login page
    login_page.open_login_page(
        config["base_url"]
    )

    # Step 2: Login
    login_page.login(
        config["username"],
        config["password"]
    )

    # Step 3: Verify Dashboard
    dashboard_page.wait_for_dashboard()

    assert dashboard_page.is_dashboard_displayed(), (
        "Login failed: Dashboard is not displayed"
    )

    # Step 4: Open PIM module
    dashboard_page.click_pim_menu()

    pim_page.wait_for_employee_list()

    # Step 5: Open Add Employee page
    pim_page.click_add_employee_tab()

    add_employee_page.wait_for_add_employee_page()

    assert add_employee_page.is_add_employee_page_displayed(), (
        "Add Employee page is not displayed"
    )

    # Step 6: Fill required employee information
    add_employee_page.fill_employee_form(
        first_name=employee["first_name"],
        middle_name=employee["middle_name"],
        last_name=employee["last_name"]
    )

    # Step 7: Verify generated Employee ID
    employee_id = add_employee_page.get_employee_id()

    assert employee_id.strip(), (
        "Employee ID is empty"
    )

    print(f"\nEmployee ID: {employee_id}")

    # Step 8: Save employee
    add_employee_page.click_save()

    # Step 9: Verify Personal Details page
    personal_details_page.wait_for_personal_details()

    assert personal_details_page.is_personal_details_displayed(), (
        "Personal Details page is not displayed"
    )

    # Step 10: Wait for saved employee data
    personal_details_page.wait.until(
        lambda driver: (
            personal_details_page.get_first_name()
            == employee["first_name"]
            and personal_details_page.get_last_name()
            == employee["last_name"]
            and personal_details_page.get_employee_id()
            == employee_id
        )
    )

    # Step 11: Verify saved information
    assert personal_details_page.get_first_name() == (
        employee["first_name"]
    ), "First Name does not match"

    assert personal_details_page.get_middle_name() == "", (
        "Middle Name should be empty"
    )

    assert personal_details_page.get_last_name() == (
        employee["last_name"]
    ), "Last Name does not match"

    assert personal_details_page.get_employee_id() == (
        employee_id
    ), "Employee ID does not match"

    print("\nEmployee created successfully!")

    print(
        f"Employee Name: "
        f"{employee['first_name']} "
        f"{employee['last_name']}"
    )

    print("Middle Name: Empty (Optional field)")

    print(f"Verified Employee ID: {employee_id}")

@pytest.mark.negative
@pytest.mark.regression
@pytest.mark.parametrize(
    "data_key, expected_required_count",
    [
        ("empty_first_name", 1),
        ("empty_last_name", 1),
        ("empty_required_fields", 2)
    ],
    ids=[
        "AUTO-PIM-03",
        "AUTO-PIM-04",
        "AUTO-PIM-05"
    ]
)
def test_auto_pim_required_fields(
    driver,
    config,
    data_key,
    expected_required_count
):

    # Initialize Page Objects
    login_page = LoginPage(
        driver,
        config["explicit_wait"]
    )

    dashboard_page = DashboardPage(
        driver,
        config["explicit_wait"]
    )

    pim_page = PIMPage(
        driver,
        config["explicit_wait"]
    )

    add_employee_page = AddEmployeePage(
        driver,
        config["explicit_wait"]
    )

    # Load test data
    employee = EMPLOYEE_DATA[data_key]

    # Step 1: Open Login page
    login_page.open_login_page(
        config["base_url"]
    )

    # Step 2: Login
    login_page.login(
        config["username"],
        config["password"]
    )

    # Step 3: Verify Dashboard
    dashboard_page.wait_for_dashboard()

    assert dashboard_page.is_dashboard_displayed(), (
        "Login failed: Dashboard is not displayed"
    )

    # Step 4: Open PIM module
    dashboard_page.click_pim_menu()

    pim_page.wait_for_employee_list()

    # Step 5: Open Add Employee page
    pim_page.click_add_employee_tab()

    add_employee_page.wait_for_add_employee_page()

    assert add_employee_page.is_add_employee_page_displayed(), (
        "Add Employee page is not displayed"
    )

    # Step 6: Fill invalid employee information
    add_employee_page.fill_employee_form(
        first_name=employee["first_name"],
        middle_name=employee["middle_name"],
        last_name=employee["last_name"]
    )

    # Display test data
    print(f"\nTest data: {data_key}")
    print(f"First Name: {employee['first_name']!r}")
    print(f"Middle Name: {employee['middle_name']!r}")
    print(f"Last Name: {employee['last_name']!r}")

    # Step 7: Click Save
    add_employee_page.click_save()

    # Step 8: Get validation messages
    required_messages = (
        add_employee_page.get_required_messages()
    )

    print(f"Validation messages: {required_messages}")

    # Step 9: Verify validation message count
    assert len(required_messages) == expected_required_count, (
        f"Expected {expected_required_count} Required messages, "
        f"but found {len(required_messages)}"
    )

    # Step 10: Verify validation message content
    for message in required_messages:
        assert message == employee["expected_message"], (
            f"Unexpected validation message: {message}"
        )

    # Step 11: Verify user remains on Add Employee page
    assert add_employee_page.is_add_employee_page_displayed(), (
        "System should remain on Add Employee page"
    )

    assert "/pim/addEmployee" in driver.current_url, (
        "System should not navigate away from Add Employee"
    )

    print(f"Expected Required messages: {expected_required_count}")
    print(f"Actual Required messages: {len(required_messages)}")
    print("Validation works correctly!")
    print("Employee creation was blocked.")

@pytest.mark.negative
@pytest.mark.regression
def test_auto_pim_06_duplicate_employee_id(driver, config):

    # Initialize Page Objects
    login_page = LoginPage(
        driver,
        config["explicit_wait"]
    )

    dashboard_page = DashboardPage(
        driver,
        config["explicit_wait"]
    )

    pim_page = PIMPage(
        driver,
        config["explicit_wait"]
    )

    add_employee_page = AddEmployeePage(
        driver,
        config["explicit_wait"]
    )

    personal_details_page = PersonalDetailsPage(
        driver,
        config["explicit_wait"]
    )

    # Load test data
    valid_employee = EMPLOYEE_DATA["valid_employee"]

    duplicate_employee = EMPLOYEE_DATA[
        "duplicate_employee_id"
    ]

    # Step 1: Login
    login_page.open_login_page(
        config["base_url"]
    )

    login_page.login(
        config["username"],
        config["password"]
    )

    dashboard_page.wait_for_dashboard()

    assert dashboard_page.is_dashboard_displayed(), (
        "Login failed"
    )

    # Step 2: Open PIM
    dashboard_page.click_pim_menu()

    pim_page.wait_for_employee_list()

    # Step 3: Open Add Employee
    pim_page.click_add_employee_tab()

    add_employee_page.wait_for_add_employee_page()

    # Step 4: Create an employee
    add_employee_page.fill_employee_form(
        first_name=valid_employee["first_name"],
        middle_name=valid_employee["middle_name"],
        last_name=valid_employee["last_name"]
    )

    existing_employee_id = (
        add_employee_page.get_employee_id()
    )

    assert existing_employee_id.strip(), (
        "Generated Employee ID is empty"
    )

    print(f"\nCreating employee with ID: {existing_employee_id}")

    add_employee_page.click_save()

    # Step 5: Verify employee was created
    personal_details_page.wait_for_personal_details()

    personal_details_page.wait.until(
        lambda driver: (
            personal_details_page.get_employee_id()
            == existing_employee_id
            and personal_details_page.get_first_name()
            == valid_employee["first_name"]
            and personal_details_page.get_last_name()
            == valid_employee["last_name"]
        )
    )

    print("Precondition employee created successfully.")

    print(f"Existing Employee ID: {existing_employee_id}")

    # Step 6: Return to Add Employee
    pim_page.click_add_employee_tab()

    add_employee_page.wait_for_add_employee_page()

    # Step 7: Fill duplicate employee information
    add_employee_page.fill_employee_form(
        first_name=duplicate_employee["first_name"],
        middle_name=duplicate_employee["middle_name"],
        last_name=duplicate_employee["last_name"]
    )

    # Step 8: Enter existing Employee ID
    add_employee_page.enter_employee_id(
        existing_employee_id
    )

    assert add_employee_page.get_employee_id() == (
        existing_employee_id
    ), "Duplicate Employee ID was not entered correctly"

    print(f"Duplicate Employee ID: {existing_employee_id}")

    # Step 9: Click Save
    add_employee_page.click_save()

    # Step 10: Wait for validation message
    expected_message = duplicate_employee[
        "expected_message"
    ]

    add_employee_page.wait.until(
        lambda driver: any(
            expected_message.lower() in message.lower()
            for message in
            add_employee_page.get_validation_messages()
        )
    )

    validation_messages = (
        add_employee_page.get_validation_messages()
    )

    print(f"Expected message: {expected_message}")

    print(f"Actual messages: {validation_messages}")

    # Step 11: Verify duplicate ID error
    assert any(
        expected_message.lower() in message.lower()
        for message in validation_messages
    ), "Duplicate Employee ID validation was not displayed"

    # Step 12: Verify user remains on Add Employee
    assert add_employee_page.is_add_employee_page_displayed(), (
        "System should remain on Add Employee page"
    )

    assert "/pim/addEmployee" in driver.current_url, (
        "System should not navigate away from Add Employee"
    )

    print("Duplicate Employee ID validation works correctly!")

    print("Duplicate employee creation was blocked.")

@pytest.mark.positive
@pytest.mark.regression
def test_auto_pim_07_cancel_add_employee(driver, config):

    # Initialize Page Objects
    login_page = LoginPage(
        driver, config["explicit_wait"]
    )

    dashboard_page = DashboardPage(
        driver, config["explicit_wait"]
    )

    pim_page = PIMPage(
        driver, config["explicit_wait"]
    )

    add_employee_page = AddEmployeePage(
        driver, config["explicit_wait"]
    )

    # Load test data
    employee = EMPLOYEE_DATA["cancel_employee"]

    # Step 1: Login
    login_page.open_login_page(config["base_url"])

    login_page.login(
        config["username"],
        config["password"]
    )

    dashboard_page.wait_for_dashboard()

    assert dashboard_page.is_dashboard_displayed(), (
        "Login failed"
    )

    # Step 2: Navigate to PIM
    dashboard_page.click_pim_menu()

    pim_page.wait_for_employee_list()

    # Step 3: Open Add Employee
    pim_page.click_add_employee_tab()

    add_employee_page.wait_for_add_employee_page()

    assert add_employee_page.is_add_employee_page_displayed(), (
        "Add Employee page was not displayed"
    )

    # Step 4: Enter employee information
    add_employee_page.fill_employee_form(
        first_name=employee["first_name"],
        middle_name=employee["middle_name"],
        last_name=employee["last_name"]
    )

    # Step 5: Get generated Employee ID
    employee_id = add_employee_page.get_employee_id()

    assert employee_id.strip(), (
        "Generated Employee ID is empty"
    )

    print(f"\nEmployee ID: {employee_id}")

    print(
        f"Employee Name: "
        f"{employee['first_name']} "
        f"{employee['middle_name']} "
        f"{employee['last_name']}"
    )

    # Step 6: Click Cancel
    add_employee_page.click_cancel()

    # Step 7: Verify navigation to Employee List
    pim_page.wait_for_employee_list()

    assert pim_page.is_employee_list_displayed(), (
        "Employee List was not displayed after Cancel"
    )

    assert "/pim/viewEmployeeList" in driver.current_url, (
        "System did not return to Employee List"
    )

    print("Cancel button returned to Employee List successfully.")

    # Step 8: Search for cancelled employee
    pim_page.search_employee_by_id(employee_id)

    print(f"Searching for cancelled Employee ID: {employee_id}")

    # Step 9: Verify no employee was created
    pim_page.wait_for_no_records()

    assert pim_page.is_no_records_found(), (
        "No Records Found message was not displayed"
    )

    actual_count = pim_page.get_employee_count()

    print("Expected employee count: 0")
    print(f"Actual employee count: {actual_count}")

    assert actual_count == 0, (
        "Employee record exists after cancelling"
    )

    print("No Records Found displayed successfully.")
    print("Cancelled employee was not found.")
    print("Cancel Add Employee works correctly!")