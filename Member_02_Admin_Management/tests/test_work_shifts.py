import pytest


pytestmark = pytest.mark.work_shifts


@pytest.mark.parametrize("case_id", ["WS01"])
def test_create_work_shift(case_id, shifts, shift_name, admin_data):
    name = shift_name()
    data = admin_data["work_shift"]

    shifts.create(name, data["from"], data["to"])

    row = shifts.find_shift(name)
    assert row is not None, f"Saved shift {name!r} is missing"
    assert shifts.cells(row)[1:5] == [name, data["from"], data["to"], data["duration"]]


@pytest.mark.parametrize("case_id", ["WS02", "WS03", "WS06"])
def test_reject_invalid_shift_name(case_id, shifts, shift_name, admin_data):
    data = admin_data["work_shift"]
    if case_id == "WS02":
        name, expected_error = "", "required"
    elif case_id == "WS03":
        name, expected_error = shift_name(), "already exists"
        shifts.create(name, data["from"], data["to"])
    else:
        name_limit = data["assumed_name_limit"]
        name, expected_error = shift_name(name_limit + 1), str(name_limit)

    shifts.open_add()
    shifts.fill_shift(name, data["from"], data["to"])
    shifts.button("Save")

    shifts.wait_for_field_error("Shift Name", expected_error)
    shifts.visible(shifts.ADD_TITLE)


@pytest.mark.parametrize("case_id", ["WS07"])
def test_reject_invalid_shift_end_time(case_id, shifts, shift_name, admin_data):
    name = shift_name()
    data = admin_data["work_shift"]
    shifts.open_add()
    shifts.fill_shift(name, data["from"], data["invalid_end"])
    shifts.button("Save")

    shifts.visible(shifts.ADD_TITLE)
    error = shifts.field_error("To").casefold()
    actual_end = shifts.visible(shifts.field("To")).get_property("value")
    reports_format_error = any(message in error for message in ("valid time", "format", "hh:mm"))
    clears_invalid_time = error == "required" and actual_end == ""
    assert reports_format_error or clears_invalid_time, (actual_end, error)
