from uuid import uuid4

import pytest


pytestmark = pytest.mark.user_management


@pytest.mark.parametrize("case_id", ["UM01"])
def test_create_user(case_id, users, user_input):
    data = user_input()
    users.create(**data)

    row = users.user_row(data["username"])
    username, role, _, status = users.cells(row)[1:5]
    assert (username, role, status) == (data["username"], data["role"], data["status"])


@pytest.mark.parametrize("case_id", ["UM02"])
def test_duplicate_username(case_id, users, user_input):
    original = user_input()
    users.create(**original)

    users.open_add()
    users.fill_user(**original)
    users.button("Save")
    users.wait_for_field_error("Username", "Already exists")
    users.visible(users.ADD_TITLE)

    rows = users.search(original["username"])
    assert len(rows) == 1
    username, role, _, status = users.cells(rows[0])[1:5]
    assert (username, role, status) == (original["username"], original["role"], original["status"])


@pytest.mark.parametrize(
    ("case_id", "changes", "field", "message"),
    [
        ("UM03", {"username": ""}, "Username", "required"),
        ("UM04", {"password": ""}, "Password", "required"),
        ("UM06", {"password": "short_password", "confirm_password": "short_password"}, "Password", "at least"),
        ("UM07", {"confirm_password": "different_password"}, "Confirm Password", "do not match"),
    ],
    ids=["UM03", "UM04", "UM06", "UM07"],
)
def test_reject_invalid_user_fields(case_id, changes, field, message, users, user_input, admin_data):
    data = user_input()
    data.update({key: admin_data["user"].get(value, value) for key, value in changes.items()})

    users.open_add()
    users.fill_user(**data)
    users.button("Save")

    users.wait_for_field_error(field, message)
    users.visible(users.ADD_TITLE)


@pytest.mark.parametrize("case_id", ["UM14"])
def test_search_nonexistent_user(case_id, users):
    assert users.search(f"huyauto_{uuid4().hex[:8]}") == []
    assert "no records found" in users.visible(users.RECORD_COUNT).text.casefold()


@pytest.mark.parametrize("case_id", ["UM11"])
def test_search_by_username(case_id, users, user_input):
    data = user_input()
    users.create(**data)

    rows = users.search(data["username"])

    assert len(rows) == 1, "Username filter should return only the test account"
    assert users.cells(rows[0])[1] == data["username"]


@pytest.mark.parametrize("case_id", ["UM17"])
def test_disable_user(case_id, users, user_input):
    data = user_input()
    users.create(**data)
    assert users.cells(users.user_row(data["username"]))[4] == "Enabled"

    users.disable(data["username"])

    assert users.cells(users.user_row(data["username"]))[4] == "Disabled"


@pytest.mark.parametrize("case_id", ["UM20"])
def test_delete_user(case_id, users, user_input):
    data = user_input()
    users.create(**data)

    users.delete_row(users.user_row(data["username"]))

    assert users.search(data["username"]) == []
    assert "no records found" in users.visible(users.RECORD_COUNT).text.casefold()
