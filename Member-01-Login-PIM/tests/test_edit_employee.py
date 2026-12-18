import pytest

from uuid import uuid4

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.pim_page import PIMPage
from pages.add_employee_page import AddEmployeePage
from pages.personal_details_page import PersonalDetailsPage


@pytest.mark.positive
@pytest.mark.regression
def test_auto_pim_15_edit_valid_first_name(driver, config):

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
    employee_id = f"ED{unique_suffix}"

    original_first_name = f"Edit{unique_suffix}"
    updated_first_name = f"Updated{unique_suffix}"

    middle_name = "Test"
    last_name = "Employee"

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
        first_name=original_first_name,
        middle_name=middle_name,
        last_name=last_name,
        employee_id=employee_id
    )

    actual_employee_id = add_employee_page.get_employee_id()

    assert actual_employee_id == employee_id, (
        "Employee ID input is incorrect"
    )

    assert employee_id.strip(), (
        "Generated Employee ID is empty"
    )

    print("\nCreating precondition employee:")
    print(f"First Name: {original_first_name}")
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
            == original_first_name

            and personal_details_page.get_middle_name()
            == middle_name

            and personal_details_page.get_last_name()
            == last_name
        )
    )

    print("Precondition employee created successfully.")

    # Step 6: Edit First Name
    print(f"Original First Name: {original_first_name}")
    print(f"Updated First Name: {updated_first_name}")

    personal_details_page.enter_first_name(
        updated_first_name
    )

    actual_input = personal_details_page.get_first_name()

    assert actual_input == updated_first_name, (
        "First Name input was not updated correctly"
    )

    print(f"First Name input: {actual_input}")

    # Wait for previous success notification to disappear
    personal_details_page.wait_invisible(
        personal_details_page.SUCCESS_MESSAGE
    )

    # Step 7: Save employee information
    personal_details_page.click_save()

    print("Save button clicked.")

    # Step 8: Verify success notification
    success_message = (
        personal_details_page.get_success_message()
    )

    print(f"Actual success message: {success_message}")

    assert "successfully updated" in success_message.lower(), (
        "Employee update success message was not displayed"
    )

    personal_details_page.wait_for_loading()

    # Step 9: Reload page to verify saved data
    personal_details_page.refresh()

    print("Personal Details page refreshed.")

    personal_details_page.wait_for_personal_details()

    personal_details_page.wait_for_loading()

    personal_details_page.wait.until(
        lambda driver: (
            personal_details_page.get_first_name()
            == updated_first_name
        )
    )

    # Step 10: Verify updated First Name
    actual_first_name = (
        personal_details_page.get_first_name()
    )

    print(f"Expected First Name: {updated_first_name}")
    print(f"Actual First Name: {actual_first_name}")

    assert actual_first_name == updated_first_name, (
        "Updated First Name was not saved"
    )

    # Step 11: Verify unchanged Middle Name
    actual_middle_name = (
        personal_details_page.get_middle_name()
    )

    print(f"Expected Middle Name: {middle_name}")
    print(f"Actual Middle Name: {actual_middle_name}")

    assert actual_middle_name == middle_name, (
        "Middle Name changed unexpectedly"
    )

    # Step 12: Verify unchanged Last Name
    actual_last_name = (
        personal_details_page.get_last_name()
    )

    print(f"Expected Last Name: {last_name}")
    print(f"Actual Last Name: {actual_last_name}")

    assert actual_last_name == last_name, (
        "Last Name changed unexpectedly"
    )

    # Step 13: Verify unchanged Employee ID
    actual_employee_id = (
        personal_details_page.get_employee_id()
    )

    print(f"Expected Employee ID: {employee_id}")
    print(f"Actual Employee ID: {actual_employee_id}")

    assert actual_employee_id == employee_id, (
        "Employee ID changed unexpectedly"
    )

    # Step 14: Verify current page
    assert (
        personal_details_page.is_personal_details_displayed()
    ), "Personal Details page was not displayed"

    print("First Name updated successfully.")
    print("Middle Name remained unchanged.")
    print("Last Name remained unchanged.")
    print("Employee ID remained unchanged.")
    print("Updated data persisted after page refresh.")
    print("Edit employee First Name works correctly!")

@pytest.mark.positive
@pytest.mark.regression
def test_auto_pim_16_edit_valid_last_name(driver, config):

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

    first_name = f"Edit{unique_suffix}"
    middle_name = "Test"

    original_last_name = "Employee"
    updated_last_name = f"Updated{unique_suffix}"

    employee_id = f"ED{unique_suffix}"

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
        last_name=original_last_name,
        employee_id=employee_id
    )

    actual_employee_id = add_employee_page.get_employee_id()

    assert actual_employee_id == employee_id, (
        "Employee ID input is incorrect"
    )

    print("\nCreating precondition employee:")
    print(f"First Name: {first_name}")
    print(f"Middle Name: {middle_name}")
    print(f"Last Name: {original_last_name}")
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
            == original_last_name
        )
    )

    print("Precondition employee created successfully.")

    # Step 6: Edit Last Name
    print(f"Original Last Name: {original_last_name}")
    print(f"Updated Last Name: {updated_last_name}")

    personal_details_page.enter_last_name(
        updated_last_name
    )

    actual_input = personal_details_page.get_last_name()

    print(f"Last Name input: {actual_input}")

    assert actual_input == updated_last_name, (
        "Last Name input was not updated correctly"
    )

    # Wait for previous success notification to disappear
    personal_details_page.wait_invisible(
        personal_details_page.SUCCESS_MESSAGE
    )

    # Step 7: Save employee information
    personal_details_page.click_save()

    print("Save button clicked.")

    # Step 8: Verify success notification
    success_message = (
        personal_details_page.get_success_message()
    )

    print(f"Actual success message: {success_message}")

    assert "successfully updated" in success_message.lower(), (
        "Employee update success message was not displayed"
    )

    personal_details_page.wait_for_loading()

    # Step 9: Reload page to verify saved data
    personal_details_page.refresh()

    print("Personal Details page refreshed.")

    personal_details_page.wait_for_personal_details()

    personal_details_page.wait_for_loading()

    personal_details_page.wait.until(
        lambda driver: (
            personal_details_page.get_last_name()
            == updated_last_name
        )
    )

    # Step 10: Verify updated Last Name
    actual_last_name = (
        personal_details_page.get_last_name()
    )

    print(f"Expected Last Name: {updated_last_name}")
    print(f"Actual Last Name: {actual_last_name}")

    assert actual_last_name == updated_last_name, (
        "Updated Last Name was not saved"
    )

    # Step 11: Verify unchanged First Name
    actual_first_name = (
        personal_details_page.get_first_name()
    )

    print(f"Expected First Name: {first_name}")
    print(f"Actual First Name: {actual_first_name}")

    assert actual_first_name == first_name, (
        "First Name changed unexpectedly"
    )

    # Step 12: Verify unchanged Middle Name
    actual_middle_name = (
        personal_details_page.get_middle_name()
    )

    print(f"Expected Middle Name: {middle_name}")
    print(f"Actual Middle Name: {actual_middle_name}")

    assert actual_middle_name == middle_name, (
        "Middle Name changed unexpectedly"
    )

    # Step 13: Verify unchanged Employee ID
    actual_employee_id = (
        personal_details_page.get_employee_id()
    )

    print(f"Expected Employee ID: {employee_id}")
    print(f"Actual Employee ID: {actual_employee_id}")

    assert actual_employee_id == employee_id, (
        "Employee ID changed unexpectedly"
    )

    # Step 14: Verify current page
    assert (
        personal_details_page.is_personal_details_displayed()
    ), "Personal Details page was not displayed"

    print("Last Name updated successfully.")
    print("First Name remained unchanged.")
    print("Middle Name remained unchanged.")
    print("Employee ID remained unchanged.")
    print("Updated data persisted after page refresh.")
    print("Edit employee Last Name works correctly!")

@pytest.mark.positive
@pytest.mark.regression
def test_auto_pim_17_edit_valid_middle_name(driver, config):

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

    first_name = f"Edit{unique_suffix}"
    original_middle_name = "Test"
    updated_middle_name = f"Updated{unique_suffix}"
    last_name = "Employee"

    employee_id = f"ED{unique_suffix}"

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
        middle_name=original_middle_name,
        last_name=last_name,
        employee_id=employee_id
    )

    actual_employee_id = add_employee_page.get_employee_id()

    assert actual_employee_id == employee_id, (
        "Employee ID input is incorrect"
    )

    print("\nCreating precondition employee:")
    print(f"First Name: {first_name}")
    print(f"Middle Name: {original_middle_name}")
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
            == original_middle_name

            and personal_details_page.get_last_name()
            == last_name
        )
    )

    print("Precondition employee created successfully.")

    # Step 6: Edit Middle Name
    print(f"Original Middle Name: {original_middle_name}")
    print(f"Updated Middle Name: {updated_middle_name}")

    personal_details_page.enter_middle_name(
        updated_middle_name
    )

    actual_input = personal_details_page.get_middle_name()

    print(f"Middle Name input: {actual_input}")

    assert actual_input == updated_middle_name, (
        "Middle Name input was not updated correctly"
    )

    # Wait for previous success notification to disappear
    personal_details_page.wait_invisible(
        personal_details_page.SUCCESS_MESSAGE
    )

    # Step 7: Save employee information
    personal_details_page.click_save()

    print("Save button clicked.")

    # Step 8: Verify success notification
    success_message = (
        personal_details_page.get_success_message()
    )

    print(f"Actual success message: {success_message}")

    assert "successfully updated" in success_message.lower(), (
        "Employee update success message was not displayed"
    )

    personal_details_page.wait_for_loading()

    # Step 9: Reload page to verify saved data
    personal_details_page.refresh()

    print("Personal Details page refreshed.")

    personal_details_page.wait_for_personal_details()

    personal_details_page.wait_for_loading()

    personal_details_page.wait.until(
        lambda driver: (
            personal_details_page.get_middle_name()
            == updated_middle_name
        )
    )

    # Step 10: Verify updated Middle Name
    actual_middle_name = (
        personal_details_page.get_middle_name()
    )

    print(f"Expected Middle Name: {updated_middle_name}")
    print(f"Actual Middle Name: {actual_middle_name}")

    assert actual_middle_name == updated_middle_name, (
        "Updated Middle Name was not saved"
    )

    # Step 11: Verify unchanged First Name
    actual_first_name = (
        personal_details_page.get_first_name()
    )

    print(f"Expected First Name: {first_name}")
    print(f"Actual First Name: {actual_first_name}")

    assert actual_first_name == first_name, (
        "First Name changed unexpectedly"
    )

    # Step 12: Verify unchanged Last Name
    actual_last_name = (
        personal_details_page.get_last_name()
    )

    print(f"Expected Last Name: {last_name}")
    print(f"Actual Last Name: {actual_last_name}")

    assert actual_last_name == last_name, (
        "Last Name changed unexpectedly"
    )

    # Step 13: Verify unchanged Employee ID
    actual_employee_id = (
        personal_details_page.get_employee_id()
    )

    print(f"Expected Employee ID: {employee_id}")
    print(f"Actual Employee ID: {actual_employee_id}")

    assert actual_employee_id == employee_id, (
        "Employee ID changed unexpectedly"
    )

    # Step 14: Verify current page
    assert (
        personal_details_page.is_personal_details_displayed()
    ), "Personal Details page was not displayed"

    print("Middle Name updated successfully.")
    print("First Name remained unchanged.")
    print("Last Name remained unchanged.")
    print("Employee ID remained unchanged.")
    print("Updated data persisted after page refresh.")
    print("Edit employee Middle Name works correctly!")

@pytest.mark.negative
@pytest.mark.regression
def test_auto_pim_18_edit_empty_first_name(driver, config):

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

    original_first_name = f"Edit{unique_suffix}"
    updated_first_name = ""

    middle_name = "Test"
    last_name = "Employee"

    employee_id = f"ED{unique_suffix}"
    expected_message = "Required"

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
        first_name=original_first_name,
        middle_name=middle_name,
        last_name=last_name,
        employee_id=employee_id
    )

    assert add_employee_page.get_employee_id() == employee_id, (
        "Employee ID input is incorrect"
    )

    print("\nCreating precondition employee:")
    print(f"First Name: {original_first_name}")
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
            == original_first_name

            and personal_details_page.get_middle_name()
            == middle_name

            and personal_details_page.get_last_name()
            == last_name
        )
    )

    print("Precondition employee created successfully.")

    # Wait for previous success notification
    personal_details_page.wait_invisible(
        personal_details_page.SUCCESS_MESSAGE
    )

    original_url = driver.current_url

    # Step 6: Clear First Name
    print(f"Original First Name: {original_first_name}")

    personal_details_page.enter_first_name(
        updated_first_name
    )

    actual_input = personal_details_page.get_first_name()

    print(f"First Name after clearing: '{actual_input}'")

    assert actual_input == "", (
        "First Name was not cleared"
    )

    # Step 7: Click Save
    personal_details_page.click_save()

    print("Save button clicked with empty First Name.")

    # Step 8: Verify validation message
    actual_message = (
        personal_details_page.get_first_name_error()
    )

    print(f"Expected validation message: {expected_message}")
    print(f"Actual validation message: {actual_message}")

    assert actual_message == expected_message, (
        f"Expected '{expected_message}', "
        f"but received '{actual_message}'"
    )

    # Step 9: Verify no successful update notification
    personal_details_page.wait_for_loading()

    success_notifications = driver.find_elements(
        *personal_details_page.SUCCESS_MESSAGE
    )

    assert not any(
        element.is_displayed()
        for element in success_notifications
    ), "Unexpected success notification was displayed"

    print("No success notification was displayed.")

    # Step 10: Verify current page
    assert (
        personal_details_page.is_personal_details_displayed()
    ), "System should remain on Personal Details"

    assert driver.current_url == original_url, (
        "System unexpectedly navigated to another page"
    )

    print("System remained on Personal Details.")

    # Step 11: Verify First Name remains empty on form
    assert personal_details_page.get_first_name() == "", (
        "First Name input should remain empty"
    )

    # Save validation evidence before refreshing
    validation_screenshot = (
        "screenshots/AUTO-PIM-18_"
        f"validation_{unique_suffix}.png"
    )

    assert personal_details_page.take_screenshot(
        validation_screenshot
    ), "Could not save validation screenshot"

    print(f"Validation screenshot: {validation_screenshot}")

    # Step 12: Refresh page
    personal_details_page.refresh()

    print("Personal Details page refreshed.")

    personal_details_page.wait_for_personal_details()

    personal_details_page.wait_for_loading()

    # Step 13: Verify original First Name was preserved
    personal_details_page.wait.until(
        lambda driver: (
            personal_details_page.get_first_name()
            == original_first_name
        )
    )

    actual_first_name = (
        personal_details_page.get_first_name()
    )

    print(f"Expected First Name: {original_first_name}")
    print(f"Actual First Name: {actual_first_name}")

    assert actual_first_name == original_first_name, (
        "Original First Name was unexpectedly changed"
    )

    # Step 14: Verify unchanged Middle Name
    actual_middle_name = (
        personal_details_page.get_middle_name()
    )

    print(f"Expected Middle Name: {middle_name}")
    print(f"Actual Middle Name: {actual_middle_name}")

    assert actual_middle_name == middle_name, (
        "Middle Name changed unexpectedly"
    )

    # Step 15: Verify unchanged Last Name
    actual_last_name = (
        personal_details_page.get_last_name()
    )

    print(f"Expected Last Name: {last_name}")
    print(f"Actual Last Name: {actual_last_name}")

    assert actual_last_name == last_name, (
        "Last Name changed unexpectedly"
    )

    # Step 16: Verify unchanged Employee ID
    actual_employee_id = (
        personal_details_page.get_employee_id()
    )

    print(f"Expected Employee ID: {employee_id}")
    print(f"Actual Employee ID: {actual_employee_id}")

    assert actual_employee_id == employee_id, (
        "Employee ID changed unexpectedly"
    )

    print("Required validation message displayed correctly.")
    print("Invalid update was rejected.")
    print("Original First Name remained unchanged.")
    print("Middle Name remained unchanged.")
    print("Last Name remained unchanged.")
    print("Employee ID remained unchanged.")
    print("Empty First Name validation works correctly!")

@pytest.mark.negative
@pytest.mark.regression
def test_auto_pim_18_edit_empty_first_name(driver, config):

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

    original_first_name = f"Edit{unique_suffix}"
    updated_first_name = ""

    middle_name = "Test"
    last_name = "Employee"

    employee_id = f"ED{unique_suffix}"
    expected_message = "Required"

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
        first_name=original_first_name,
        middle_name=middle_name,
        last_name=last_name,
        employee_id=employee_id
    )

    assert add_employee_page.get_employee_id() == employee_id, (
        "Employee ID input is incorrect"
    )

    print("\nCreating precondition employee:")
    print(f"First Name: {original_first_name}")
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
            == original_first_name

            and personal_details_page.get_middle_name()
            == middle_name

            and personal_details_page.get_last_name()
            == last_name
        )
    )

    print("Precondition employee created successfully.")

    # Wait for previous success notification
    personal_details_page.wait_invisible(
        personal_details_page.SUCCESS_MESSAGE
    )

    original_url = driver.current_url

    # Step 6: Clear First Name
    print(f"Original First Name: {original_first_name}")

    personal_details_page.enter_first_name(
        updated_first_name
    )

    actual_input = personal_details_page.get_first_name()

    print(f"First Name after clearing: '{actual_input}'")

    assert actual_input == "", (
        "First Name was not cleared"
    )

    # Step 7: Click Save
    personal_details_page.click_save()

    print("Save button clicked with empty First Name.")

    # Step 8: Verify validation message
    actual_message = (
        personal_details_page.get_first_name_error()
    )

    print(f"Expected validation message: {expected_message}")
    print(f"Actual validation message: {actual_message}")

    assert actual_message == expected_message, (
        f"Expected '{expected_message}', "
        f"but received '{actual_message}'"
    )

    # Step 9: Verify no successful update notification
    personal_details_page.wait_for_loading()

    success_notifications = driver.find_elements(
        *personal_details_page.SUCCESS_MESSAGE
    )

    assert not any(
        element.is_displayed()
        for element in success_notifications
    ), "Unexpected success notification was displayed"

    print("No success notification was displayed.")

    # Step 10: Verify current page
    assert (
        personal_details_page.is_personal_details_displayed()
    ), "System should remain on Personal Details"

    assert driver.current_url == original_url, (
        "System unexpectedly navigated to another page"
    )

    print("System remained on Personal Details.")

    # Step 11: Verify First Name remains empty on form
    assert personal_details_page.get_first_name() == "", (
        "First Name input should remain empty"
    )

    # Save validation evidence before refreshing
    validation_screenshot = (
        "screenshots/AUTO-PIM-18_"
        f"validation_{unique_suffix}.png"
    )

    assert personal_details_page.take_screenshot(
        validation_screenshot
    ), "Could not save validation screenshot"

    print(f"Validation screenshot: {validation_screenshot}")

    # Step 12: Refresh page
    personal_details_page.refresh()

    print("Personal Details page refreshed.")

    personal_details_page.wait_for_personal_details()

    personal_details_page.wait_for_loading()

    # Step 13: Verify original First Name was preserved
    personal_details_page.wait.until(
        lambda driver: (
            personal_details_page.get_first_name()
            == original_first_name
        )
    )

    actual_first_name = (
        personal_details_page.get_first_name()
    )

    print(f"Expected First Name: {original_first_name}")
    print(f"Actual First Name: {actual_first_name}")

    assert actual_first_name == original_first_name, (
        "Original First Name was unexpectedly changed"
    )

    # Step 14: Verify unchanged Middle Name
    actual_middle_name = (
        personal_details_page.get_middle_name()
    )

    print(f"Expected Middle Name: {middle_name}")
    print(f"Actual Middle Name: {actual_middle_name}")

    assert actual_middle_name == middle_name, (
        "Middle Name changed unexpectedly"
    )

    # Step 15: Verify unchanged Last Name
    actual_last_name = (
        personal_details_page.get_last_name()
    )

    print(f"Expected Last Name: {last_name}")
    print(f"Actual Last Name: {actual_last_name}")

    assert actual_last_name == last_name, (
        "Last Name changed unexpectedly"
    )

    # Step 16: Verify unchanged Employee ID
    actual_employee_id = (
        personal_details_page.get_employee_id()
    )

    print(f"Expected Employee ID: {employee_id}")
    print(f"Actual Employee ID: {actual_employee_id}")

    assert actual_employee_id == employee_id, (
        "Employee ID changed unexpectedly"
    )

    print("Required validation message displayed correctly.")
    print("Invalid update was rejected.")
    print("Original First Name remained unchanged.")
    print("Middle Name remained unchanged.")
    print("Last Name remained unchanged.")
    print("Employee ID remained unchanged.")
    print("Empty First Name validation works correctly!")

@pytest.mark.negative
@pytest.mark.regression
def test_auto_pim_19_edit_empty_last_name(driver, config):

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

    first_name = f"Edit{unique_suffix}"
    middle_name = "Test"

    original_last_name = "Employee"
    updated_last_name = ""

    employee_id = f"ED{unique_suffix}"
    expected_message = "Required"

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
        last_name=original_last_name,
        employee_id=employee_id
    )

    assert add_employee_page.get_employee_id() == employee_id, (
        "Employee ID input is incorrect"
    )

    print("\nCreating precondition employee:")
    print(f"First Name: {first_name}")
    print(f"Middle Name: {middle_name}")
    print(f"Last Name: {original_last_name}")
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
            == original_last_name
        )
    )

    print("Precondition employee created successfully.")

    # Wait for previous success notification
    personal_details_page.wait_invisible(
        personal_details_page.SUCCESS_MESSAGE
    )

    original_url = driver.current_url

    # Step 6: Clear Last Name
    print(f"Original Last Name: {original_last_name}")

    personal_details_page.enter_last_name(
        updated_last_name
    )

    actual_input = personal_details_page.get_last_name()

    print(f"Last Name after clearing: '{actual_input}'")

    assert actual_input == "", (
        "Last Name was not cleared"
    )

    # Step 7: Click Save
    personal_details_page.click_save()

    print("Save button clicked with empty Last Name.")

    # Step 8: Verify validation message
    actual_message = (
        personal_details_page.get_last_name_error()
    )

    print(f"Expected validation message: {expected_message}")
    print(f"Actual validation message: {actual_message}")

    assert actual_message == expected_message, (
        f"Expected '{expected_message}', "
        f"but received '{actual_message}'"
    )

    # Step 9: Verify no successful update notification
    personal_details_page.wait_for_loading()

    success_notifications = driver.find_elements(
        *personal_details_page.SUCCESS_MESSAGE
    )

    assert not any(
        element.is_displayed()
        for element in success_notifications
    ), "Unexpected success notification was displayed"

    print("No success notification was displayed.")

    # Step 10: Verify current page
    assert (
        personal_details_page.is_personal_details_displayed()
    ), "System should remain on Personal Details"

    assert driver.current_url == original_url, (
        "System unexpectedly navigated to another page"
    )

    print("System remained on Personal Details.")

    # Step 11: Verify Last Name remains empty on form
    assert personal_details_page.get_last_name() == "", (
        "Last Name input should remain empty"
    )

    # Save validation evidence before refreshing
    validation_screenshot = (
        "screenshots/AUTO-PIM-19_"
        f"validation_{unique_suffix}.png"
    )

    assert personal_details_page.take_screenshot(
        validation_screenshot
    ), "Could not save validation screenshot"

    print(f"Validation screenshot: {validation_screenshot}")

    # Step 12: Refresh page
    personal_details_page.refresh()

    print("Personal Details page refreshed.")

    personal_details_page.wait_for_personal_details()

    personal_details_page.wait_for_loading()

    # Step 13: Verify original Last Name was preserved
    personal_details_page.wait.until(
        lambda driver: (
            personal_details_page.get_last_name()
            == original_last_name
        )
    )

    actual_last_name = (
        personal_details_page.get_last_name()
    )

    print(f"Expected Last Name: {original_last_name}")
    print(f"Actual Last Name: {actual_last_name}")

    assert actual_last_name == original_last_name, (
        "Original Last Name was unexpectedly changed"
    )

    # Step 14: Verify unchanged First Name
    actual_first_name = (
        personal_details_page.get_first_name()
    )

    print(f"Expected First Name: {first_name}")
    print(f"Actual First Name: {actual_first_name}")

    assert actual_first_name == first_name, (
        "First Name changed unexpectedly"
    )

    # Step 15: Verify unchanged Middle Name
    actual_middle_name = (
        personal_details_page.get_middle_name()
    )

    print(f"Expected Middle Name: {middle_name}")
    print(f"Actual Middle Name: {actual_middle_name}")

    assert actual_middle_name == middle_name, (
        "Middle Name changed unexpectedly"
    )

    # Step 16: Verify unchanged Employee ID
    actual_employee_id = (
        personal_details_page.get_employee_id()
    )

    print(f"Expected Employee ID: {employee_id}")
    print(f"Actual Employee ID: {actual_employee_id}")

    assert actual_employee_id == employee_id, (
        "Employee ID changed unexpectedly"
    )

    print("Required validation message displayed correctly.")
    print("Invalid update was rejected.")
    print("Original Last Name remained unchanged.")
    print("First Name remained unchanged.")
    print("Middle Name remained unchanged.")
    print("Employee ID remained unchanged.")
    print("Empty Last Name validation works correctly!")

@pytest.mark.positive
@pytest.mark.regression
def test_auto_pim_20_edit_first_and_last_name(driver, config):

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

    original_first_name = f"Edit{unique_suffix}"
    original_last_name = "Employee"

    updated_first_name = f"UpdatedFirst{unique_suffix}"
    updated_last_name = f"UpdatedLast{unique_suffix}"

    middle_name = "Test"
    employee_id = f"ED{unique_suffix}"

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
        first_name=original_first_name,
        middle_name=middle_name,
        last_name=original_last_name,
        employee_id=employee_id
    )

    assert add_employee_page.get_employee_id() == employee_id, (
        "Employee ID input is incorrect"
    )

    print("\nCreating precondition employee:")
    print(f"First Name: {original_first_name}")
    print(f"Middle Name: {middle_name}")
    print(f"Last Name: {original_last_name}")
    print(f"Employee ID: {employee_id}")

    add_employee_page.click_save()

    # Step 5: Verify employee creation
    personal_details_page.wait_for_personal_details()

    personal_details_page.wait.until(
        lambda driver: (
            personal_details_page.get_employee_id()
            == employee_id

            and personal_details_page.get_first_name()
            == original_first_name

            and personal_details_page.get_middle_name()
            == middle_name

            and personal_details_page.get_last_name()
            == original_last_name
        )
    )

    print("Precondition employee created successfully.")

    # Wait for previous success notification
    personal_details_page.wait_invisible(
        personal_details_page.SUCCESS_MESSAGE
    )

    original_url = driver.current_url

    # Step 6: Edit First Name
    print(f"Original First Name: {original_first_name}")
    print(f"Updated First Name: {updated_first_name}")

    personal_details_page.enter_first_name(
        updated_first_name
    )

    # Step 7: Edit Last Name
    print(f"Original Last Name: {original_last_name}")
    print(f"Updated Last Name: {updated_last_name}")

    personal_details_page.enter_last_name(
        updated_last_name
    )

    # Step 8: Verify both input values before saving
    actual_first_name_input = (
        personal_details_page.get_first_name()
    )

    actual_last_name_input = (
        personal_details_page.get_last_name()
    )

    print(f"First Name input: {actual_first_name_input}")
    print(f"Last Name input: {actual_last_name_input}")

    assert actual_first_name_input == updated_first_name, (
        "First Name input is incorrect"
    )

    assert actual_last_name_input == updated_last_name, (
        "Last Name input is incorrect"
    )

    # Step 9: Save both changes simultaneously
    personal_details_page.click_save()

    print("Save button clicked for both name changes.")

    # Step 10: Verify success notification
    success_message = (
        personal_details_page.get_success_message()
    )

    print(f"Actual success message: {success_message}")

    assert "successfully updated" in success_message.lower(), (
        "Employee update success message was not displayed"
    )

    personal_details_page.wait_for_loading()

    # Step 11: Verify current page
    assert driver.current_url == original_url, (
        "System unexpectedly navigated to another page"
    )

    assert (
        personal_details_page.is_personal_details_displayed()
    ), "Personal Details page was not displayed"

    # Step 12: Refresh page to verify persisted data
    personal_details_page.refresh()

    print("Personal Details page refreshed.")

    personal_details_page.wait_for_personal_details()

    personal_details_page.wait_for_loading()

    personal_details_page.wait.until(
        lambda driver: (
            personal_details_page.get_first_name()
            == updated_first_name

            and personal_details_page.get_last_name()
            == updated_last_name
        )
    )

    # Step 13: Verify updated First Name
    actual_first_name = (
        personal_details_page.get_first_name()
    )

    print(f"Expected First Name: {updated_first_name}")
    print(f"Actual First Name: {actual_first_name}")

    assert actual_first_name == updated_first_name, (
        "Updated First Name was not saved"
    )

    # Step 14: Verify updated Last Name
    actual_last_name = (
        personal_details_page.get_last_name()
    )

    print(f"Expected Last Name: {updated_last_name}")
    print(f"Actual Last Name: {actual_last_name}")

    assert actual_last_name == updated_last_name, (
        "Updated Last Name was not saved"
    )

    # Step 15: Verify unchanged Middle Name
    actual_middle_name = (
        personal_details_page.get_middle_name()
    )

    print(f"Expected Middle Name: {middle_name}")
    print(f"Actual Middle Name: {actual_middle_name}")

    assert actual_middle_name == middle_name, (
        "Middle Name changed unexpectedly"
    )

    # Step 16: Verify unchanged Employee ID
    actual_employee_id = (
        personal_details_page.get_employee_id()
    )

    print(f"Expected Employee ID: {employee_id}")
    print(f"Actual Employee ID: {actual_employee_id}")

    assert actual_employee_id == employee_id, (
        "Employee ID changed unexpectedly"
    )

    # Step 17: Verify current page after refresh
    assert (
        personal_details_page.is_personal_details_displayed()
    ), "Personal Details page was not displayed"

    print("First Name updated successfully.")
    print("Last Name updated successfully.")
    print("Both name changes were saved together.")
    print("Middle Name remained unchanged.")
    print("Employee ID remained unchanged.")
    print("Updated data persisted after page refresh.")
    print("Edit multiple employee name fields works correctly!")

@pytest.mark.positive
@pytest.mark.regression
def test_auto_pim_21_verify_updated_employee_persistence(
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

    original_first_name = f"Edit{unique_suffix}"
    original_middle_name = "Test"
    original_last_name = "Employee"

    updated_first_name = f"SavedFirst{unique_suffix}"
    updated_middle_name = f"SavedMiddle{unique_suffix}"
    updated_last_name = f"SavedLast{unique_suffix}"

    employee_id = f"ED{unique_suffix}"

    expected_full_name = (
        f"{updated_first_name} "
        f"{updated_middle_name} "
        f"{updated_last_name}"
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
        first_name=original_first_name,
        middle_name=original_middle_name,
        last_name=original_last_name,
        employee_id=employee_id
    )

    assert add_employee_page.get_employee_id() == employee_id, (
        "Employee ID input is incorrect"
    )

    print("\nCreating precondition employee:")
    print(f"First Name: {original_first_name}")
    print(f"Middle Name: {original_middle_name}")
    print(f"Last Name: {original_last_name}")
    print(f"Employee ID: {employee_id}")

    add_employee_page.click_save()

    # Step 5: Verify employee creation
    personal_details_page.wait_for_personal_details()

    personal_details_page.wait.until(
        lambda driver: (
            personal_details_page.get_employee_id()
            == employee_id

            and personal_details_page.get_first_name()
            == original_first_name

            and personal_details_page.get_middle_name()
            == original_middle_name

            and personal_details_page.get_last_name()
            == original_last_name
        )
    )

    print("Precondition employee created successfully.")

    personal_details_page.wait_invisible(
        personal_details_page.SUCCESS_MESSAGE
    )

    original_profile_url = driver.current_url

    # Step 6: Update all name fields
    personal_details_page.enter_first_name(
        updated_first_name
    )

    personal_details_page.enter_middle_name(
        updated_middle_name
    )

    personal_details_page.enter_last_name(
        updated_last_name
    )

    print("\nUpdated employee information:")
    print(f"First Name: {updated_first_name}")
    print(f"Middle Name: {updated_middle_name}")
    print(f"Last Name: {updated_last_name}")

    # Step 7: Verify input values
    assert (
        personal_details_page.get_first_name()
        == updated_first_name
    ), "First Name input is incorrect"

    assert (
        personal_details_page.get_middle_name()
        == updated_middle_name
    ), "Middle Name input is incorrect"

    assert (
        personal_details_page.get_last_name()
        == updated_last_name
    ), "Last Name input is incorrect"

    # Step 8: Save updated information
    personal_details_page.click_save()

    print("Save button clicked.")

    # Step 9: Verify success notification
    success_message = (
        personal_details_page.get_success_message()
    )

    print(f"Actual success message: {success_message}")

    assert "successfully updated" in success_message.lower(), (
        "Employee update success message was not displayed"
    )

    personal_details_page.wait_for_loading()

    # Step 10: Return to Employee List
    pim_page.click_employee_list()

    pim_page.wait_for_employee_list()
    pim_page.wait_for_employee_table()

    assert pim_page.is_employee_list_displayed(), (
        "Employee List was not displayed"
    )

    print("Returned to Employee List.")

    # Step 11: Search employee by ID
    pim_page.search_employee_by_id(employee_id)

    pim_page.wait_for_employee_id_result(employee_id)

    actual_count = pim_page.get_employee_count()

    print(f"Search result count: {actual_count}")

    assert actual_count == 1, (
        "Search should return exactly one employee"
    )

    assert pim_page.get_employee_ids() == [employee_id], (
        "Search returned an incorrect Employee ID"
    )

    # Step 12: Verify updated name in Employee List
    actual_employee_names = (
        pim_page.get_employee_names()
    )

    print(f"Expected employee name: {expected_full_name}")
    print(f"Actual employee names: {actual_employee_names}")

    assert actual_employee_names == [expected_full_name], (
        "Employee List did not display the updated name"
    )

    print("Updated employee name displayed correctly in list.")

    # Save Employee List evidence
    list_screenshot = (
        "screenshots/AUTO-PIM-21_"
        f"employee_list_{unique_suffix}.png"
    )

    assert pim_page.take_screenshot(list_screenshot), (
        "Could not save Employee List screenshot"
    )

    print(f"Employee List screenshot: {list_screenshot}")

    # Step 13: Reopen employee profile
    pim_page.open_employee_by_id(employee_id)

    personal_details_page.wait_for_personal_details()
    personal_details_page.wait_for_loading()

    print("Employee profile reopened successfully.")

    # Step 14: Verify correct employee profile
    assert driver.current_url == original_profile_url, (
        "System opened an incorrect employee profile"
    )

    # Step 15: Wait for saved employee data
    personal_details_page.wait.until(
        lambda driver: (
            personal_details_page.get_first_name()
            == updated_first_name

            and personal_details_page.get_middle_name()
            == updated_middle_name

            and personal_details_page.get_last_name()
            == updated_last_name

            and personal_details_page.get_employee_id()
            == employee_id
        )
    )

    # Step 16: Read persisted data
    actual_first_name = (
        personal_details_page.get_first_name()
    )

    actual_middle_name = (
        personal_details_page.get_middle_name()
    )

    actual_last_name = (
        personal_details_page.get_last_name()
    )

    actual_employee_id = (
        personal_details_page.get_employee_id()
    )

    print("\nVerifying persisted employee data:")

    print(f"Expected First Name: {updated_first_name}")
    print(f"Actual First Name: {actual_first_name}")

    print(f"Expected Middle Name: {updated_middle_name}")
    print(f"Actual Middle Name: {actual_middle_name}")

    print(f"Expected Last Name: {updated_last_name}")
    print(f"Actual Last Name: {actual_last_name}")

    print(f"Expected Employee ID: {employee_id}")
    print(f"Actual Employee ID: {actual_employee_id}")

    # Step 17: Verify persisted First Name
    assert actual_first_name == updated_first_name, (
        "Updated First Name was not persisted"
    )

    # Step 18: Verify persisted Middle Name
    assert actual_middle_name == updated_middle_name, (
        "Updated Middle Name was not persisted"
    )

    # Step 19: Verify persisted Last Name
    assert actual_last_name == updated_last_name, (
        "Updated Last Name was not persisted"
    )

    # Step 20: Verify unchanged Employee ID
    assert actual_employee_id == employee_id, (
        "Employee ID changed unexpectedly"
    )

    # Step 21: Verify current page
    assert (
        personal_details_page.is_personal_details_displayed()
    ), "Personal Details page was not displayed"

    print("First Name persisted successfully.")
    print("Middle Name persisted successfully.")
    print("Last Name persisted successfully.")
    print("Employee ID remained unchanged.")
    print("Employee List and Personal Details are consistent.")
    print("Updated employee data persisted after reopening.")
    print("Employee data persistence works correctly!")