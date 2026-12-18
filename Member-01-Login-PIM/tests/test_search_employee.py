from uuid import uuid4
import json
from pathlib import Path

import pytest

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.pim_page import PIMPage
from pages.add_employee_page import AddEmployeePage
from pages.personal_details_page import PersonalDetailsPage
from selenium.webdriver.support import expected_conditions as EC


# Load test data
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "test_data" / "employee_data.json"

with open(DATA_FILE, "r", encoding="utf-8") as file:
    EMPLOYEE_DATA = json.load(file)


@pytest.mark.positive
@pytest.mark.regression
def test_auto_pim_08_search_by_valid_employee_id(driver, config):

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

    personal_details_page = PersonalDetailsPage(
        driver, config["explicit_wait"]
    )

    # Load employee data
    employee = EMPLOYEE_DATA["valid_employee"]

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

    # Step 4: Create precondition employee
    add_employee_page.fill_employee_form(
        first_name=employee["first_name"],
        middle_name=employee["middle_name"],
        last_name=employee["last_name"]
    )

    employee_id = add_employee_page.get_employee_id()

    assert employee_id.strip(), (
        "Generated Employee ID is empty"
    )

    print(f"\nCreating employee with ID: {employee_id}")

    add_employee_page.click_save()

    personal_details_page.wait_for_personal_details()

    personal_details_page.wait.until(
        lambda driver: (
            personal_details_page.get_employee_id()
            == employee_id

            and personal_details_page.get_first_name()
            == employee["first_name"]

            and personal_details_page.get_last_name()
            == employee["last_name"]
        )
    )

    print("Precondition employee created successfully.")

    # Step 5: Return to Employee List
    pim_page.click_employee_list()

    pim_page.wait_for_employee_list()

    assert pim_page.is_employee_list_displayed(), (
        "Employee List was not displayed"
    )

    # Step 6: Search by valid Employee ID
    print(f"Searching Employee ID: {employee_id}")

    pim_page.search_employee_by_id(employee_id)

    # Step 7: Wait for search results
    pim_page.wait_for_employee_id_result(employee_id)

    # Step 8: Verify employee count
    actual_count = pim_page.get_employee_count()

    print("Expected employee count: 1")
    print(f"Actual employee count: {actual_count}")

    assert actual_count == 1, (
        "Search should return exactly one employee"
    )

    # Step 9: Verify Employee ID
    actual_employee_ids = pim_page.get_employee_ids()

    print(f"Expected Employee ID: {employee_id}")
    print(f"Actual Employee IDs: {actual_employee_ids}")

    assert actual_employee_ids == [employee_id], (
        "Search returned an incorrect Employee ID"
    )

    # Step 10: Verify employee name
    rows = pim_page.get_employee_rows()

    employee_row_text = rows[0].text

    assert employee["first_name"] in employee_row_text, (
        "Employee first name was not found"
    )

    assert employee["last_name"] in employee_row_text, (
        "Employee last name was not found"
    )

    print("Employee ID matched successfully.")
    print("Employee name matched successfully.")
    print("Search by valid Employee ID works correctly!")

@pytest.mark.positive
@pytest.mark.regression
def test_auto_pim_09_search_by_valid_employee_name(driver, config):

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

    personal_details_page = PersonalDetailsPage(
        driver, config["explicit_wait"]
    )

    # Generate unique employee name
    unique_suffix = uuid4().hex[:8]

    first_name = f"Search{unique_suffix}"
    middle_name = ""
    last_name = "Employee"

    full_name = f"{first_name} {last_name}"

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

    # Step 4: Create precondition employee
    add_employee_page.fill_employee_form(
        first_name=first_name,
        middle_name=middle_name,
        last_name=last_name
    )

    employee_id = add_employee_page.get_employee_id()

    assert employee_id.strip(), (
        "Generated Employee ID is empty"
    )

    print(f"\nCreating employee: {full_name}")
    print(f"Employee ID: {employee_id}")

    add_employee_page.click_save()

    personal_details_page.wait_for_personal_details()

    personal_details_page.wait.until(
        lambda driver: (
            personal_details_page.get_employee_id()
            == employee_id

            and personal_details_page.get_first_name()
            == first_name

            and personal_details_page.get_last_name()
            == last_name
        )
    )

    print("Precondition employee created successfully.")

    # Step 5: Return to Employee List
    pim_page.click_employee_list()

    pim_page.wait_for_employee_list()

    assert pim_page.is_employee_list_displayed(), (
        "Employee List was not displayed"
    )

    # Step 6: Search by employee name
    print(f"Searching Employee Name: {full_name}")

    pim_page.search_employee_by_name(full_name)

    # Step 7: Wait for correct employee
    pim_page.wait_for_employee_id_result(employee_id)

    # Step 8: Verify employee count
    actual_count = pim_page.get_employee_count()

    print("Expected employee count: 1")
    print(f"Actual employee count: {actual_count}")

    assert actual_count == 1, (
        "Search should return exactly one employee"
    )

    # Step 9: Verify Employee ID
    actual_employee_ids = pim_page.get_employee_ids()

    print(f"Expected Employee ID: {employee_id}")
    print(f"Actual Employee IDs: {actual_employee_ids}")

    assert actual_employee_ids == [employee_id], (
        "Search returned an incorrect Employee ID"
    )

    # Step 10: Verify employee name
    actual_employee_names = pim_page.get_employee_names()

    print(f"Expected Employee Name: {full_name}")
    print(f"Actual Employee Names: {actual_employee_names}")

    assert actual_employee_names == [full_name], (
        "Search returned an incorrect employee name"
    )

    print("Employee ID matched successfully.")
    print("Employee name matched successfully.")
    print("Search by valid employee name works correctly!")

@pytest.mark.negative
@pytest.mark.regression
def test_auto_pim_10_search_by_nonexistent_employee_id(driver, config):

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

    # Generate an unlikely existing Employee ID
    nonexistent_employee_id = f"ZZ{uuid4().hex[:8]}"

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

    assert pim_page.is_employee_list_displayed(), (
        "Employee List was not displayed"
    )

    # Step 3: Search by non-existent Employee ID
    print(
        f"\nSearching non-existent Employee ID: "
        f"{nonexistent_employee_id}"
    )

    pim_page.search_employee_by_id(
        nonexistent_employee_id
    )

    # Step 4: Wait for no records
    pim_page.wait_for_no_records()

    # Step 5: Verify No Records Found message
    assert pim_page.is_no_records_found(), (
        "No Records Found message was not displayed"
    )

    print("Expected message: No Records Found")
    print("Actual message: No Records Found")

    # Step 6: Verify employee count
    actual_count = pim_page.get_employee_count()

    print("Expected employee count: 0")
    print(f"Actual employee count: {actual_count}")

    assert actual_count == 0, (
        "Search returned unexpected employee records"
    )

    # Step 7: Verify Employee ID results
    actual_employee_ids = pim_page.get_employee_ids()

    print("Expected Employee IDs: []")
    print(f"Actual Employee IDs: {actual_employee_ids}")

    assert actual_employee_ids == [], (
        "Search should not return any Employee IDs"
    )

    # Step 8: Verify current page
    assert pim_page.is_employee_list_displayed(), (
        "System should remain on Employee List"
    )

    print("No Records Found displayed successfully.")
    print("No unexpected employee records were found.")
    print("Search by non-existent Employee ID works correctly!")

@pytest.mark.negative
@pytest.mark.regression
def test_auto_pim_11_search_by_nonexistent_employee_name(driver, config):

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

    # Generate non-existent employee name
    nonexistent_name = f"Unknown{uuid4().hex[:8]}"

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
    pim_page.wait_for_employee_table()

    assert pim_page.is_employee_list_displayed(), (
        "Employee List was not displayed"
    )

    # Step 3: Enter non-existent employee name
    print(
        f"\nSearching non-existent Employee Name: "
        f"{nonexistent_name}"
    )

    pim_page.enter_employee_name(nonexistent_name)

    actual_input = pim_page.get_employee_name_input()

    assert actual_input == nonexistent_name, (
        "Employee Name input is incorrect"
    )

    print(f"Employee Name input: {actual_input}")

    # Step 4: Verify autocomplete suggestions
    actual_suggestion_message = (
        pim_page.wait_for_no_employee_suggestions()
    )

    print("Expected suggestion message: No Records Found")
    print(
        f"Actual suggestion message: "
        f"{actual_suggestion_message}"
    )

    assert actual_suggestion_message == "No Records Found", (
        "Unexpected autocomplete suggestion message"
    )

    # Step 5: Click Search
    pim_page.click_search()

    print("Search button clicked.")

    # Wait for autocomplete dropdown to disappear
    pim_page.wait_invisible(
        pim_page.EMPLOYEE_NAME_SUGGESTIONS
    )

    # Step 6: Wait for empty search results
    pim_page.wait_for_no_records()

    assert pim_page.is_no_records_found(), (
        "No Records Found message was not displayed"
    )

    print("Expected search result: No Records Found")
    print("Actual search result: No Records Found")

    # Step 7: Verify employee count
    actual_count = pim_page.get_employee_count()

    print("Expected employee count: 0")
    print(f"Actual employee count: {actual_count}")

    assert actual_count == 0, (
        "Search returned unexpected employee records"
    )

    # Step 8: Verify employee IDs
    actual_employee_ids = pim_page.get_employee_ids()

    print("Expected Employee IDs: []")
    print(f"Actual Employee IDs: {actual_employee_ids}")

    assert actual_employee_ids == [], (
        "Unexpected Employee IDs were found"
    )

    # Step 9: Verify employee names
    actual_employee_names = pim_page.get_employee_names()

    print("Expected Employee Names: []")
    print(f"Actual Employee Names: {actual_employee_names}")

    assert actual_employee_names == [], (
        "Unexpected employee names were found"
    )

    # Step 10: Verify current page
    assert pim_page.is_employee_list_displayed(), (
        "System should remain on Employee List"
    )

    print("No matching employee suggestions were found.")
    print("No unexpected employee records were found.")
    print("Search by non-existent employee name works correctly!")

@pytest.mark.positive
@pytest.mark.regression
def test_auto_pim_12_search_by_name_and_id(driver, config):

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

    personal_details_page = PersonalDetailsPage(
        driver, config["explicit_wait"]
    )

    # Generate unique employee name
    unique_suffix = uuid4().hex[:8]

    first_name = f"Combined{unique_suffix}"
    middle_name = ""
    last_name = "Employee"

    full_name = f"{first_name} {last_name}"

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

    # Step 4: Create precondition employee
    add_employee_page.fill_employee_form(
        first_name=first_name,
        middle_name=middle_name,
        last_name=last_name
    )

    employee_id = add_employee_page.get_employee_id()

    assert employee_id.strip(), (
        "Generated Employee ID is empty"
    )

    print(f"\nCreating employee: {full_name}")
    print(f"Employee ID: {employee_id}")

    add_employee_page.click_save()

    personal_details_page.wait_for_personal_details()

    personal_details_page.wait.until(
        lambda driver: (
            personal_details_page.get_employee_id()
            == employee_id

            and personal_details_page.get_first_name()
            == first_name

            and personal_details_page.get_last_name()
            == last_name
        )
    )

    print("Precondition employee created successfully.")

    # Step 5: Return to Employee List
    pim_page.click_employee_list()

    pim_page.wait_for_employee_list()

    assert pim_page.is_employee_list_displayed(), (
        "Employee List was not displayed"
    )

    # Step 6: Search using both conditions
    print(f"Searching Employee Name: {full_name}")
    print(f"Searching Employee ID: {employee_id}")

    pim_page.search_employee_by_name_and_id(
        employee_name=full_name,
        employee_id=employee_id
    )

    # Step 7: Wait for matching employee
    pim_page.wait_for_employee_id_result(employee_id)

    # Step 8: Verify employee count
    actual_count = pim_page.get_employee_count()

    print("Expected employee count: 1")
    print(f"Actual employee count: {actual_count}")

    assert actual_count == 1, (
        "Combined search should return exactly one employee"
    )

    # Step 9: Verify Employee ID
    actual_employee_ids = pim_page.get_employee_ids()

    print(f"Expected Employee ID: {employee_id}")
    print(f"Actual Employee IDs: {actual_employee_ids}")

    assert actual_employee_ids == [employee_id], (
        "Search returned an incorrect Employee ID"
    )

    # Step 10: Verify Employee Name
    actual_employee_names = pim_page.get_employee_names()

    print(f"Expected Employee Name: {full_name}")
    print(f"Actual Employee Names: {actual_employee_names}")

    assert actual_employee_names == [full_name], (
        "Search returned an incorrect Employee Name"
    )

    # Step 11: Verify current page
    assert pim_page.is_employee_list_displayed(), (
        "System should remain on Employee List"
    )

    print("Employee ID matched successfully.")
    print("Employee name matched successfully.")
    print("Combined search by name and ID works correctly!")

@pytest.mark.positive
@pytest.mark.regression
def test_auto_pim_13_search_without_filter_criteria(driver, config):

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
    pim_page.wait_for_employee_table()

    assert pim_page.is_employee_list_displayed(), (
        "Employee List was not displayed"
    )

    # Step 3: Wait for initial employee records
    pim_page.wait.until(
        lambda driver: pim_page.get_employee_count() > 0
    )

    pim_page.wait_for_loading()

    initial_count = pim_page.get_employee_count()
    initial_ids = pim_page.get_employee_ids()

    print(f"\nInitial employee count: {initial_count}")
    print(f"Initial Employee IDs: {initial_ids}")

    assert initial_count > 0, (
        "Precondition failed: No employees exist"
    )

    # Step 4: Verify empty search fields
    employee_name = pim_page.get_employee_name_input()

    employee_id = pim_page.get_attribute(
        pim_page.EMPLOYEE_ID_INPUT,
        "value"
    )

    print(f"Employee Name input: '{employee_name}'")
    print(f"Employee ID input: '{employee_id}'")

    assert employee_name == "", (
        "Employee Name should be empty"
    )

    assert employee_id == "", (
        "Employee ID should be empty"
    )

    # Store an existing row to detect table refresh
    initial_row = pim_page.get_employee_rows()[0]

    # Step 5: Search without entering criteria
    pim_page.click_search()

    print("Search button clicked without filter criteria.")

    # Step 6: Wait for search results to refresh
    pim_page.wait.until(
        lambda driver: EC.staleness_of(initial_row)(driver)
    )

    pim_page.wait_for_employee_table()

    pim_page.wait.until(
        lambda driver: pim_page.get_employee_count() > 0
    )

    # Step 7: Verify employee count
    actual_count = pim_page.get_employee_count()

    print(f"Expected employee count: {initial_count}")
    print(f"Actual employee count: {actual_count}")

    assert actual_count == initial_count, (
        "Employee count changed unexpectedly"
    )

    # Step 8: Verify Employee IDs
    actual_ids = pim_page.get_employee_ids()

    print(f"Expected Employee IDs: {initial_ids}")
    print(f"Actual Employee IDs: {actual_ids}")

    assert sorted(actual_ids) == sorted(initial_ids), (
        "Employee list changed unexpectedly"
    )

    # Step 9: Verify current page
    assert pim_page.is_employee_list_displayed(), (
        "System should remain on Employee List"
    )

    print("Employee count matched successfully.")
    print("Employee IDs matched successfully.")
    print("Search without filter criteria works correctly!")

@pytest.mark.positive
@pytest.mark.regression
def test_auto_pim_14_reset_employee_search_filters(driver, config):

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

    personal_details_page = PersonalDetailsPage(
        driver, config["explicit_wait"]
    )

    # Generate independent test data
    unique_suffix = uuid4().hex[:8]

    first_name = f"Reset{unique_suffix}"
    middle_name = "Test"
    last_name = "Employee"

    employee_id = f"RS{unique_suffix}"

    employee_name = (
        f"{first_name} {middle_name} {last_name}"
    )

    assert len(employee_id) <= 10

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
    pim_page.wait_for_employee_table()

    assert pim_page.is_employee_list_displayed(), (
        "Employee List was not displayed"
    )

    # Step 3: Create precondition employee
    pim_page.click_add_employee_tab()

    add_employee_page.wait_for_add_employee_page()

    add_employee_page.fill_employee_form(
        first_name=first_name,
        middle_name=middle_name,
        last_name=last_name,
        employee_id=employee_id
    )

    assert add_employee_page.get_employee_id() == employee_id

    print("\nCreating precondition employee:")
    print(f"First Name: {first_name}")
    print(f"Middle Name: {middle_name}")
    print(f"Last Name: {last_name}")
    print(f"Employee ID: {employee_id}")

    add_employee_page.click_save()

    personal_details_page.wait_for_personal_details()

    personal_details_page.wait.until(
        lambda driver: (
            personal_details_page.get_employee_id()
            == employee_id

            and personal_details_page.get_first_name()
            == first_name

            and personal_details_page.get_middle_name()
            == middle_name

            and personal_details_page.get_last_name()
            == last_name
        )
    )

    print("Precondition employee created successfully.")

    personal_details_page.wait_invisible(
        personal_details_page.SUCCESS_MESSAGE
    )

    # Step 4: Return to Employee List
    pim_page.click_employee_list()

    pim_page.wait_for_employee_list()
    pim_page.wait_for_employee_table()

    pim_page.wait.until(
        lambda driver: pim_page.get_employee_count() > 1
    )

    pim_page.wait_for_loading()

    initial_count = pim_page.get_employee_count()
    initial_ids = pim_page.get_employee_ids()

    print("\nReturned to Employee List.")
    print(f"Initial employee count: {initial_count}")
    print(f"Initial Employee IDs: {initial_ids}")

    assert initial_count > 1, (
        "Precondition failed: Not enough employee records"
    )

    # Step 5: Search using generated name and ID
    print(f"\nSearching Employee Name: {employee_name}")
    print(f"Searching Employee ID: {employee_id}")

    pim_page.search_employee_by_name_and_id(
        employee_name=employee_name,
        employee_id=employee_id
    )

    pim_page.wait_for_employee_id_result(employee_id)

    filtered_count = pim_page.get_employee_count()

    actual_ids = pim_page.get_employee_ids()
    actual_names = pim_page.get_employee_names()

    print(f"Filtered employee count: {filtered_count}")
    print(f"Expected Employee ID: {employee_id}")
    print(f"Actual Employee IDs: {actual_ids}")
    print(f"Expected Employee Name: {employee_name}")
    print(f"Actual Employee Names: {actual_names}")

    assert filtered_count == 1, (
        "Search should return exactly one employee"
    )

    assert actual_ids == [employee_id], (
        "Filtered Employee ID is incorrect"
    )

    assert actual_names == [employee_name], (
        "Filtered Employee Name is incorrect"
    )

    print("Correct employee found successfully.")

    # Step 6: Verify filters before Reset
    name_before_reset = pim_page.get_employee_name_input()

    id_before_reset = pim_page.get_attribute(
        pim_page.EMPLOYEE_ID_INPUT,
        "value"
    )

    print(f"Employee Name before Reset: '{name_before_reset}'")
    print(f"Employee ID before Reset: '{id_before_reset}'")

    assert " ".join(name_before_reset.split()) == employee_name, (
        "Employee Name filter is incorrect before Reset"
    )

    assert id_before_reset == employee_id, (
        "Employee ID filter is incorrect before Reset"
    )

    before_reset_screenshot = (
        f"screenshots/AUTO-PIM-14_before_reset_"
        f"{unique_suffix}.png"
    )

    assert pim_page.take_screenshot(
        before_reset_screenshot
    )

    print(f"Before-reset screenshot: {before_reset_screenshot}")

    # Step 7: Click Reset
    filtered_row = pim_page.get_employee_rows()[0]

    pim_page.click_reset()

    print("\nReset button clicked.")

    # Step 8: Wait for search fields to be cleared
    pim_page.wait.until(
        lambda driver: (
            pim_page.get_employee_name_input() == ""

            and pim_page.get_attribute(
                pim_page.EMPLOYEE_ID_INPUT,
                "value"
            ) == ""
        )
    )

    actual_name_input = pim_page.get_employee_name_input()

    actual_id_input = pim_page.get_attribute(
        pim_page.EMPLOYEE_ID_INPUT,
        "value"
    )

    print(f"Employee Name after Reset: '{actual_name_input}'")
    print(f"Employee ID after Reset: '{actual_id_input}'")

    assert actual_name_input == "", (
        "Employee Name was not cleared"
    )

    assert actual_id_input == "", (
        "Employee ID was not cleared"
    )

    # Step 9: Wait for employee list restoration
    pim_page.wait.until(
        EC.staleness_of(filtered_row)
    )

    pim_page.wait_for_employee_table()

    pim_page.wait.until(
        lambda driver: pim_page.get_employee_count() > 1
    )

    pim_page.wait_for_loading()

    restored_count = pim_page.get_employee_count()
    restored_ids = pim_page.get_employee_ids()

    print(f"Initial employee count: {initial_count}")
    print(f"Filtered employee count: {filtered_count}")
    print(f"Restored employee count: {restored_count}")
    print(f"Restored Employee IDs: {restored_ids}")

    assert restored_count > filtered_count, (
        "Employee list was not expanded after Reset"
    )

    assert len(restored_ids) == restored_count, (
        "Restored employee records are incomplete"
    )

    after_reset_screenshot = (
        f"screenshots/AUTO-PIM-14_after_reset_"
        f"{unique_suffix}.png"
    )

    assert pim_page.take_screenshot(
        after_reset_screenshot
    )

    print(f"After-reset screenshot: {after_reset_screenshot}")

    # Step 10: Log changes in shared demo data
    added_ids = set(restored_ids) - set(initial_ids)
    missing_ids = set(initial_ids) - set(restored_ids)

    if added_ids or missing_ids:

        print(
            "NOTICE: Visible employee records changed "
            "during the test."
        )

        print(
            f"Newly visible Employee IDs: "
            f"{sorted(added_ids)}"
        )

        print(
            f"No longer visible Employee IDs: "
            f"{sorted(missing_ids)}"
        )

    # Step 11: Verify unfiltered Search
    restored_row = pim_page.get_employee_rows()[0]

    pim_page.click_search()

    print("\nVerifying restored list using empty search criteria.")

    pim_page.wait.until(
        EC.staleness_of(restored_row)
    )

    pim_page.wait_for_employee_table()

    pim_page.wait.until(
        lambda driver: pim_page.get_employee_count() > 1
    )

    pim_page.wait_for_loading()

    unfiltered_count = pim_page.get_employee_count()
    unfiltered_ids = pim_page.get_employee_ids()

    print(f"Reset employee count: {restored_count}")
    print(f"Unfiltered search count: {unfiltered_count}")

    # Verify unfiltered search results
    assert unfiltered_count > filtered_count, (
        "Search without filters should return multiple employees"
    )

    assert len(unfiltered_ids) == unfiltered_count, (
        "Unfiltered employee records are incomplete"
    )

    # Compare visible records for diagnostic purposes
    restored_id_set = set(restored_ids)
    unfiltered_id_set = set(unfiltered_ids)

    common_ids = restored_id_set & unfiltered_id_set

    added_ids = unfiltered_id_set - restored_id_set
    missing_ids = restored_id_set - unfiltered_id_set

    print(f"Common Employee IDs: {len(common_ids)}")

    if (
        restored_count != unfiltered_count
        or sorted(restored_ids) != sorted(unfiltered_ids)
    ):

        print(
            "NOTICE: Visible employee records differ "
            "between Reset and unfiltered Search."
        )

        print(
            f"Newly visible Employee IDs: "
            f"{sorted(added_ids)}"
        )

        print(
            f"No longer visible Employee IDs: "
            f"{sorted(missing_ids)}"
        )

        print(
            "Exact record equality is not asserted "
            "because the demo environment contains dynamic data."
        )

    else:

        print(
            "Reset and unfiltered Search returned "
            "identical employee records."
        )

    # Step 12: Verify current page and filter values
    assert pim_page.is_employee_list_displayed(), (
        "System should remain on Employee List"
    )

    assert pim_page.get_employee_name_input() == "", (
        "Employee Name filter should remain empty"
    )

    assert pim_page.get_attribute(
        pim_page.EMPLOYEE_ID_INPUT,
        "value"
    ) == "", (
        "Employee ID filter should remain empty"
    )

    print("\nEmployee Name cleared successfully.")
    print("Employee ID cleared successfully.")
    print("Employee list restored successfully.")
    print("Unfiltered search returned multiple employees.")
    print("Reset employee search filters works correctly!")