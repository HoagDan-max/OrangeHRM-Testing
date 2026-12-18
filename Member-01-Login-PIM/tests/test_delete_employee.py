import pytest
from uuid import uuid4

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.pim_page import PIMPage
from pages.add_employee_page import AddEmployeePage
from pages.personal_details_page import PersonalDetailsPage


@pytest.mark.positive
@pytest.mark.regression
def test_auto_pim_22_delete_valid_employee(driver, config):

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

    # Generate unique test data
    unique_suffix = uuid4().hex[:8]

    first_name = f"Delete{unique_suffix}"
    middle_name = "Test"
    last_name = "Employee"

    employee_id = f"DL{unique_suffix}"

    expected_full_name = (
        f"{first_name} {middle_name} {last_name}"
    )

    expected_dialog_title = "Are you Sure?"

    expected_dialog_message = (
        "The selected record will be permanently deleted. "
        "Are you sure you want to continue?"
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

    # Step 3: Open Add Employee
    pim_page.click_add_employee_tab()

    add_employee_page.wait_for_add_employee_page()

    # Step 4: Create precondition employee
    add_employee_page.fill_employee_form(
        first_name=first_name,
        middle_name=middle_name,
        last_name=last_name,
        employee_id=employee_id
    )

    assert add_employee_page.get_employee_id() == employee_id, (
        "Employee ID input is incorrect"
    )

    print("\nCreating precondition employee:")
    print(f"First Name: {first_name}")
    print(f"Middle Name: {middle_name}")
    print(f"Last Name: {last_name}")
    print(f"Employee ID: {employee_id}")

    add_employee_page.click_save()

    # Step 5: Verify employee creation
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

    # Step 6: Return to Employee List
    pim_page.click_employee_list()

    pim_page.wait_for_employee_list()
    pim_page.wait_for_employee_table()

    print("Returned to Employee List.")

    # Step 7: Search employee by ID
    pim_page.search_employee_by_id(employee_id)

    pim_page.wait_for_employee_id_result(employee_id)

    actual_count = pim_page.get_employee_count()

    print(f"Search result count: {actual_count}")

    assert actual_count == 1, (
        "Search should return exactly one employee"
    )

    assert pim_page.get_employee_ids() == [employee_id], (
        "Incorrect employee found"
    )

    actual_names = pim_page.get_employee_names()

    print(f"Expected employee name: {expected_full_name}")
    print(f"Actual employee names: {actual_names}")

    assert actual_names == [expected_full_name], (
        "Employee name does not match test data"
    )

    print("Correct employee found successfully.")

    # Step 8: Capture employee before deletion
    before_delete_screenshot = (
        "screenshots/AUTO-PIM-22_"
        f"before_delete_{unique_suffix}.png"
    )

    assert pim_page.take_screenshot(
        before_delete_screenshot
    ), "Could not save before-delete screenshot"

    print(
        f"Before-delete screenshot: "
        f"{before_delete_screenshot}"
    )

    # Step 9: Click Delete
    pim_page.click_delete_employee_by_id(employee_id)

    # Step 10: Verify confirmation dialog
    pim_page.wait_for_delete_dialog()

    assert pim_page.is_delete_dialog_displayed(), (
        "Delete confirmation dialog was not displayed"
    )

    actual_dialog_title = (
        pim_page.get_delete_dialog_title()
    )

    actual_dialog_message = " ".join(
        pim_page.get_delete_dialog_message().split()
    )

    print(f"Expected dialog title: {expected_dialog_title}")
    print(f"Actual dialog title: {actual_dialog_title}")

    assert actual_dialog_title == expected_dialog_title, (
        "Incorrect delete confirmation title"
    )

    print(
        f"Expected dialog message: "
        f"{expected_dialog_message}"
    )

    print(
        f"Actual dialog message: "
        f"{actual_dialog_message}"
    )

    assert actual_dialog_message == expected_dialog_message, (
        "Incorrect delete confirmation message"
    )

    print("Delete confirmation dialog displayed correctly.")

    # Step 11: Capture confirmation dialog
    confirmation_screenshot = (
        "screenshots/AUTO-PIM-22_"
        f"confirmation_{unique_suffix}.png"
    )

    assert pim_page.take_screenshot(
        confirmation_screenshot
    ), "Could not save confirmation screenshot"

    print(
        f"Confirmation screenshot: "
        f"{confirmation_screenshot}"
    )

    # Step 12: Confirm deletion
    pim_page.confirm_delete_employee()

    print("Yes, Delete button clicked.")

    # Step 13: Verify success notification
    success_message = (
        pim_page.get_delete_success_message()
    )

    print(f"Actual success message: {success_message}")

    assert "successfully deleted" in success_message.lower(), (
        "Employee deletion success message was not displayed"
    )

    print("Employee deletion success message displayed.")

    # Step 14: Wait for deletion to complete
    pim_page.wait_for_delete_dialog_closed()

    pim_page.wait_for_loading()

    assert pim_page.is_employee_list_displayed(), (
        "System should remain on Employee List"
    )

    # Step 15: Search deleted employee again
    pim_page.search_employee_by_id(employee_id)

    pim_page.wait_for_no_records()

    # Step 16: Verify deleted employee no longer exists
    actual_count = pim_page.get_employee_count()

    actual_ids = pim_page.get_employee_ids()

    actual_names = pim_page.get_employee_names()

    print(f"Deleted Employee ID: {employee_id}")
    print(f"Expected record count: 0")
    print(f"Actual record count: {actual_count}")
    print(f"Actual Employee IDs: {actual_ids}")
    print(f"Actual Employee Names: {actual_names}")

    assert actual_count == 0, (
        "Deleted employee still exists in search results"
    )

    assert actual_ids == [], (
        "Employee ID still exists in search results"
    )

    assert actual_names == [], (
        "Employee name still exists in search results"
    )

    assert pim_page.is_no_records_found(), (
        "No Records Found message was not displayed"
    )

    assert pim_page.is_employee_list_displayed(), (
        "System should remain on Employee List"
    )

    print("Employee deleted successfully.")
    print("Deleted employee ID was not found.")
    print("Deleted employee name was not found.")
    print("No Records Found displayed correctly.")
    print("Delete employee functionality works correctly!")


@pytest.mark.positive
@pytest.mark.regression
def test_auto_pim_23_delete_multiple_employees(driver, config):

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

    # Generate unique test data
    unique_suffix = uuid4().hex[:7]

    common_first_name = f"BulkDelete{unique_suffix}"

    middle_name = "Test"

    employees = [
        {
            "first_name": common_first_name,
            "middle_name": middle_name,
            "last_name": "EmployeeOne",
            "employee_id": f"BD{unique_suffix}1"
        },
        {
            "first_name": common_first_name,
            "middle_name": middle_name,
            "last_name": "EmployeeTwo",
            "employee_id": f"BD{unique_suffix}2"
        }
    ]

    assert all(
        len(employee["employee_id"]) <= 10
        for employee in employees
    ), "Employee ID must not exceed 10 characters"

    expected_ids = [
        employee["employee_id"]
        for employee in employees
    ]

    expected_names = [
        (
            f"{employee['first_name']} "
            f"{employee['middle_name']} "
            f"{employee['last_name']}"
        )
        for employee in employees
    ]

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

    # Step 3: Create two precondition employees
    for employee in employees:

        pim_page.click_add_employee_tab()

        add_employee_page.wait_for_add_employee_page()

        add_employee_page.fill_employee_form(
            first_name=employee["first_name"],
            middle_name=employee["middle_name"],
            last_name=employee["last_name"],
            employee_id=employee["employee_id"]
        )

        assert (
            add_employee_page.get_employee_id()
            == employee["employee_id"]
        ), "Employee ID input is incorrect"

        print("\nCreating precondition employee:")

        print(f"First Name: {employee['first_name']}")
        print(f"Middle Name: {employee['middle_name']}")
        print(f"Last Name: {employee['last_name']}")
        print(f"Employee ID: {employee['employee_id']}")

        add_employee_page.click_save()

        personal_details_page.wait_for_personal_details()

        personal_details_page.wait.until(
            lambda driver: (
                personal_details_page.get_employee_id()
                == employee["employee_id"]

                and personal_details_page.get_first_name()
                == employee["first_name"]

                and personal_details_page.get_middle_name()
                == employee["middle_name"]

                and personal_details_page.get_last_name()
                == employee["last_name"]
            )
        )

        print("Precondition employee created successfully.")

        personal_details_page.wait_invisible(
            personal_details_page.SUCCESS_MESSAGE
        )

    print("\nBoth precondition employees created.")

    # Step 4: Return to Employee List
    pim_page.click_employee_list()

    pim_page.wait_for_employee_list()

    pim_page.wait_for_employee_table()

    print("Returned to Employee List.")

    # Step 5: Search by common First Name
    pim_page.search_employee_by_partial_name(
        common_first_name
    )

    pim_page.wait_for_employee_ids_result(
        expected_ids
    )

    actual_count = pim_page.get_employee_count()

    actual_ids = pim_page.get_employee_ids()

    actual_names = pim_page.get_employee_names()

    print(f"Search result count: {actual_count}")
    print(f"Expected Employee IDs: {expected_ids}")
    print(f"Actual Employee IDs: {actual_ids}")
    print(f"Expected employee names: {expected_names}")
    print(f"Actual employee names: {actual_names}")

    assert actual_count == 2, (
        "Search should return exactly two employees"
    )

    assert sorted(actual_ids) == sorted(expected_ids), (
        "Incorrect employees found"
    )

    assert sorted(actual_names) == sorted(expected_names), (
        "Employee names do not match test data"
    )

    # Verify the correct ID-name pairs
    expected_records = dict(
        zip(expected_ids, expected_names)
    )

    actual_records = dict(
        zip(actual_ids, actual_names)
    )

    assert actual_records == expected_records, (
        "Employee ID and name pairs do not match"
    )

    print("Both correct employees found successfully.")

    # Step 6: Capture before deletion
    before_delete_screenshot = (
        "screenshots/AUTO-PIM-23_"
        f"before_delete_{unique_suffix}.png"
    )

    assert pim_page.take_screenshot(
        before_delete_screenshot
    ), "Could not save before-delete screenshot"

    print(
        f"Before-delete screenshot: "
        f"{before_delete_screenshot}"
    )

    # Step 7: Select employees individually
    for employee_id in expected_ids:

        pim_page.select_employee_by_id(employee_id)

    pim_page.wait_for_selected_employee_ids(
        expected_ids
    )

    selected_ids = pim_page.get_selected_employee_ids()

    print(f"Expected selected IDs: {expected_ids}")
    print(f"Actual selected IDs: {selected_ids}")

    assert sorted(selected_ids) == sorted(expected_ids), (
        "Incorrect employees selected"
    )

    selected_message = (
        pim_page.get_records_selected_message()
    )

    print(f"Selection message: {selected_message}")

    assert selected_message == "(2) Records Selected", (
        "Incorrect number of selected employees"
    )

    print("Both employees selected successfully.")

    # Step 8: Capture selected employees
    selected_screenshot = (
        "screenshots/AUTO-PIM-23_"
        f"selected_{unique_suffix}.png"
    )

    assert pim_page.take_screenshot(
        selected_screenshot
    ), "Could not save selected employees screenshot"

    print(f"Selected screenshot: {selected_screenshot}")

    # Step 9: Click Delete Selected
    pim_page.click_delete_selected()

    # Step 10: Verify confirmation dialog
    pim_page.wait_for_delete_dialog()

    expected_dialog_title = "Are you Sure?"

    expected_dialog_message = (
        "The selected record will be permanently deleted. "
        "Are you sure you want to continue?"
    )

    actual_dialog_title = (
        pim_page.get_delete_dialog_title()
    )

    actual_dialog_message = " ".join(
        pim_page.get_delete_dialog_message().split()
    )

    print(f"Actual dialog title: {actual_dialog_title}")

    print(f"Actual dialog message: {actual_dialog_message}")

    assert actual_dialog_title == expected_dialog_title, (
        "Incorrect confirmation dialog title"
    )

    assert actual_dialog_message == expected_dialog_message, (
        "Incorrect confirmation dialog message"
    )

    print("Bulk delete confirmation dialog displayed correctly.")

    # Step 11: Capture confirmation dialog
    confirmation_screenshot = (
        "screenshots/AUTO-PIM-23_"
        f"confirmation_{unique_suffix}.png"
    )

    assert pim_page.take_screenshot(
        confirmation_screenshot
    ), "Could not save confirmation screenshot"

    print(
        f"Confirmation screenshot: "
        f"{confirmation_screenshot}"
    )

    # Safety check before permanent deletion
    assert sorted(
        pim_page.get_selected_employee_ids()
    ) == sorted(expected_ids), (
        "Unexpected employee selection before deletion"
    )

    # Step 12: Confirm bulk deletion
    pim_page.confirm_delete_employee()

    print("Yes, Delete button clicked.")

    # Step 13: Verify success notification
    success_message = (
        pim_page.get_delete_success_message()
    )

    print(f"Actual success message: {success_message}")

    assert "successfully deleted" in success_message.lower(), (
        "Bulk deletion success message was not displayed"
    )

    pim_page.wait_for_delete_dialog_closed()

    pim_page.wait_for_loading()

    print("Bulk deletion completed successfully.")

    # Step 14: Clear filters before verification
    pim_page.click_reset()

    pim_page.wait_for_employee_table()

    pim_page.wait.until(
        lambda driver: (
            pim_page.get_employee_name_input() == ""
            and driver.find_element(
                *pim_page.EMPLOYEE_ID_INPUT
            ).get_attribute("value") == ""
        )
    )

    # Step 15: Search each deleted employee
    for employee_id in expected_ids:

        print(f"\nVerifying deleted Employee ID: {employee_id}")

        pim_page.search_employee_by_id(employee_id)

        pim_page.wait_for_no_records()

        actual_count = pim_page.get_employee_count()

        actual_ids = pim_page.get_employee_ids()

        print(f"Expected record count: 0")
        print(f"Actual record count: {actual_count}")
        print(f"Actual Employee IDs: {actual_ids}")

        assert actual_count == 0, (
            f"Employee {employee_id} still exists"
        )

        assert actual_ids == [], (
            f"Employee {employee_id} was found after deletion"
        )

        assert pim_page.is_no_records_found(), (
            "No Records Found message was not displayed"
        )

        verification_screenshot = (
            "screenshots/AUTO-PIM-23_"
            f"deleted_{employee_id}.png"
        )

        assert pim_page.take_screenshot(
            verification_screenshot
        ), "Could not save verification screenshot"

        print(
            f"Verification screenshot: "
            f"{verification_screenshot}"
        )

        print(f"Employee {employee_id} was not found.")

    assert pim_page.is_employee_list_displayed(), (
        "System should remain on Employee List"
    )

    print("\nBoth employees deleted successfully.")
    print("Both deleted Employee IDs were not found.")
    print("No unrelated employee was selected for deletion.")
    print("Bulk Delete Employee works correctly!")


@pytest.mark.positive
@pytest.mark.regression
def test_auto_pim_24_verify_deleted_employee_persistence(
    driver, config
):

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

    # Generate unique test data
    unique_suffix = uuid4().hex[:8]

    first_name = f"PersistDelete{unique_suffix}"
    middle_name = "Test"
    last_name = "Employee"

    employee_id = f"DP{unique_suffix}"

    expected_full_name = (
        f"{first_name} {middle_name} {last_name}"
    )

    assert len(employee_id) <= 10, (
        "Employee ID must not exceed 10 characters"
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

    pim_page.click_add_employee_tab()

    add_employee_page.wait_for_add_employee_page()

    # Step 3: Create precondition employee
    add_employee_page.fill_employee_form(
        first_name=first_name,
        middle_name=middle_name,
        last_name=last_name,
        employee_id=employee_id
    )

    assert add_employee_page.get_employee_id() == employee_id, (
        "Employee ID input is incorrect"
    )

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

    # Step 5: Verify employee exists before deletion
    pim_page.search_employee_by_id(employee_id)

    pim_page.wait_for_employee_id_result(employee_id)

    assert pim_page.get_employee_count() == 1, (
        "Expected exactly one employee before deletion"
    )

    assert pim_page.get_employee_ids() == [employee_id], (
        "Incorrect employee found"
    )

    assert pim_page.get_employee_names() == [
        expected_full_name
    ], "Employee name does not match test data"

    print("Employee exists before deletion.")
    print(f"Verified Employee ID: {employee_id}")
    print(f"Verified employee name: {expected_full_name}")

    before_delete_screenshot = (
        "screenshots/AUTO-PIM-24_"
        f"before_delete_{unique_suffix}.png"
    )

    assert pim_page.take_screenshot(
        before_delete_screenshot
    ), "Could not save before-delete screenshot"

    print(f"Before-delete screenshot: {before_delete_screenshot}")

    # Step 6: Delete employee
    pim_page.click_delete_employee_by_id(employee_id)

    pim_page.wait_for_delete_dialog()

    assert pim_page.get_delete_dialog_title() == (
        "Are you Sure?"
    ), "Incorrect delete confirmation title"

    expected_dialog_message = (
        "The selected record will be permanently deleted. "
        "Are you sure you want to continue?"
    )

    actual_dialog_message = " ".join(
        pim_page.get_delete_dialog_message().split()
    )

    assert actual_dialog_message == expected_dialog_message, (
        "Incorrect delete confirmation message"
    )

    pim_page.confirm_delete_employee()

    success_message = pim_page.get_delete_success_message()

    print(f"Actual success message: {success_message}")

    assert "successfully deleted" in success_message.lower(), (
        "Employee deletion success message was not displayed"
    )

    pim_page.wait_for_delete_dialog_closed()
    pim_page.wait_for_loading()

    print("Employee deleted successfully.")

    # Step 7: Verify immediately after deletion
    print("\nVerification 1: Immediately after deletion")

    pim_page.search_employee_by_id(employee_id)

    pim_page.wait_for_no_records()

    assert pim_page.get_employee_count() == 0, (
        "Employee still exists immediately after deletion"
    )

    assert pim_page.get_employee_ids() == [], (
        "Deleted Employee ID was found"
    )

    assert pim_page.is_no_records_found(), (
        "No Records Found message was not displayed"
    )

    print("Expected record count: 0")
    print(f"Actual record count: {pim_page.get_employee_count()}")
    print("Deleted employee was not found.")

    immediate_screenshot = (
        "screenshots/AUTO-PIM-24_"
        f"after_delete_{unique_suffix}.png"
    )

    assert pim_page.take_screenshot(
        immediate_screenshot
    ), "Could not save after-delete screenshot"

    print(f"Screenshot: {immediate_screenshot}")

    # Step 8: Refresh Employee List
    print("\nVerification 2: After page refresh")

    pim_page.refresh()

    pim_page.wait_for_employee_list()
    pim_page.wait_for_employee_table()
    pim_page.wait_for_loading()

    print("Employee List refreshed successfully.")

    pim_page.search_employee_by_id(employee_id)

    pim_page.wait_for_no_records()

    assert pim_page.get_employee_count() == 0, (
        "Deleted employee reappeared after page refresh"
    )

    assert pim_page.get_employee_ids() == [], (
        "Deleted Employee ID was found after refresh"
    )

    assert pim_page.is_no_records_found(), (
        "No Records Found message was not displayed"
    )

    print("Expected record count: 0")
    print(f"Actual record count: {pim_page.get_employee_count()}")
    print("Deleted employee did not reappear after refresh.")

    refresh_screenshot = (
        "screenshots/AUTO-PIM-24_"
        f"after_refresh_{unique_suffix}.png"
    )

    assert pim_page.take_screenshot(
        refresh_screenshot
    ), "Could not save after-refresh screenshot"

    print(f"Screenshot: {refresh_screenshot}")

    # Step 9: Logout
    print("\nLogging out of OrangeHRM.")

    dashboard_page.logout()

    assert login_page.is_login_page_displayed(), (
        "Logout failed"
    )

    print("Logout successful.")

    # Step 10: Login again
    print("Logging in again.")

    login_page.login(
        config["username"],
        config["password"]
    )

    dashboard_page.wait_for_dashboard()

    assert dashboard_page.is_dashboard_displayed(), (
        "Login after logout failed"
    )

    print("New login successful.")

    # Step 11: Return to PIM
    dashboard_page.click_pim_menu()

    pim_page.wait_for_employee_list()
    pim_page.wait_for_employee_table()

    # Step 12: Verify after logging in again
    print("\nVerification 3: After logout and login")

    pim_page.search_employee_by_id(employee_id)

    pim_page.wait_for_no_records()

    actual_count = pim_page.get_employee_count()
    actual_ids = pim_page.get_employee_ids()
    actual_names = pim_page.get_employee_names()

    print(f"Deleted Employee ID: {employee_id}")
    print("Expected record count: 0")
    print(f"Actual record count: {actual_count}")
    print(f"Actual Employee IDs: {actual_ids}")
    print(f"Actual Employee Names: {actual_names}")

    assert actual_count == 0, (
        "Deleted employee reappeared after login"
    )

    assert actual_ids == [], (
        "Deleted Employee ID was found after login"
    )

    assert actual_names == [], (
        "Deleted employee name was found after login"
    )

    assert pim_page.is_no_records_found(), (
        "No Records Found message was not displayed"
    )

    assert pim_page.is_employee_list_displayed(), (
        "System should remain on Employee List"
    )

    relogin_screenshot = (
        "screenshots/AUTO-PIM-24_"
        f"after_relogin_{unique_suffix}.png"
    )

    assert pim_page.take_screenshot(
        relogin_screenshot
    ), "Could not save after-relogin screenshot"

    print(f"Screenshot: {relogin_screenshot}")

    # Final result
    print("\nEmployee deletion persistence verification:")
    print("Immediately after deletion: PASS")
    print("After page refresh: PASS")
    print("After logout and login: PASS")
    print("Deleted employee did not reappear.")
    print("Employee deletion persistence works correctly!")