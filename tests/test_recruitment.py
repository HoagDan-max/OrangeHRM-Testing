import unittest
import time

from pages.candidate_page import CandidatePage
from pages.vacancy_page import VacancyPage
from testdata.loader import load
from tests.base_test import BaseTest, run_with_html_report

DATA = load("recruitment_data")
MSG = DATA["messages"]
INVALID = {c["id"]: c for c in DATA["candidate_invalid_cases"]}


class RecruitmentTest(BaseTest):

    def setUp(self):
        super().setUp()
        self.candidate_page = CandidatePage(self.driver)
        self.vacancy_page = VacancyPage(self.driver)

    # ---------- helper ----------
    def _create_candidate(self):
        """Tạo sẵn 1 ứng viên mới (không trùng) -> dùng cho REC10, REC13, REC15."""
        data = load("recruitment_data")["candidate_valid"]
        self.candidate_page.add_candidate(data)
        self.candidate_page.wait_saved()
        return data

    def _check_invalid_case(self, case_id):
        case = INVALID[case_id]
        self.candidate_page.open_add_form()
        self.candidate_page.fill_form(case)
        self.candidate_page.click_save()

        error = self.candidate_page.get_field_error(case["error_field"])
        if case_id in ["REC02_blank_first_name", "REC03_blank_last_name", "REC04_blank_email", "REC05_invalid_email_format"]:
            self.driver.execute_script("window.scrollTo(0, 0);")
        self.screenshot(case_id)

        self.assertEqual(error, case["error_message"],
                         f"Trường '{case['error_field']}': mong đợi '{case['error_message']}', thực tế '{error}'")
        self.assertTrue(self.candidate_page.is_still_on_add_form(),
                        "Form không hợp lệ nhưng vẫn được lưu")

    # REC01 - Thêm ứng viên hợp lệ
    def test_rec01_add_valid_candidate(self):
        data = load("recruitment_data")["candidate_valid"]
        self.candidate_page.add_candidate(data)
        self.candidate_page.wait_saved()
        self.screenshot("REC01_Add_Valid_Candidate")

        self.assertEqual(self.candidate_page.get_value("first_name"), data["first_name"])
        self.assertEqual(self.candidate_page.get_value("last_name"), data["last_name"])
        self.assertEqual(self.candidate_page.get_value("email"), data["email"])

    # REC02 - Bỏ trống First Name
    def test_rec02_blank_first_name(self):
        self._check_invalid_case("REC02_blank_first_name")

    # REC03 - Bỏ trống Last Name
    def test_rec03_blank_last_name(self):
        self._check_invalid_case("REC03_blank_last_name")

    # REC04 - Bỏ trống Email
    def test_rec04_blank_email(self):
        self._check_invalid_case("REC04_blank_email")

    # REC05 - Email sai định dạng
    def test_rec05_invalid_email_format(self):
        self._check_invalid_case("REC05_invalid_email_format")

    # REC10 - Tìm ứng viên theo tên
    def test_rec10_search_candidate_by_name(self):
        cand = self._create_candidate()
        self.candidate_page.open_list()
        selected = self.candidate_page.search_by_name(cand["first_name"])
        rows = self.candidate_page.wait_for_rows()
        self.screenshot("REC10_Search_By_Name")

        self.assertTrue(selected, "Autocomplete không gợi ý ứng viên vừa tạo")
        self.assertGreaterEqual(len(rows), 1, "Không có kết quả nào sau khi tìm")
        self.assertIn(cand["first_name"], rows[0].text)

    # REC12 - Tìm ứng viên không tồn tại
    def test_rec12_search_candidate_not_found(self):
        self.candidate_page.open_list()
        self.candidate_page.search_by_name(DATA["search"]["not_found_name"])
        outcome = self.candidate_page.not_found_outcome()
        self.screenshot("REC12_Search_Not_Found")

        self.assertIn(outcome, ("invalid", "no_records"),
                      "Không thấy 'Invalid' hay 'No Records Found' cho ứng viên không tồn tại")

    # REC13 - Cập nhật ứng viên
    def test_rec13_update_candidate(self):
        self._create_candidate()
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)
        self.screenshot("REC13_Before_Update_Candidate")
        new = DATA["candidate_update"]
        self.candidate_page.enable_edit()
        self.candidate_page.fill_form(new)
        saved = self.candidate_page.save_changes(MSG["updated"])
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(5)
        self.screenshot("REC13_Update_Candidate")
        self.assertTrue(saved, f"Không thấy thông báo '{MSG['updated']}' sau khi lưu")

        self.candidate_page.reload_profile()
        self.assertEqual(self.candidate_page.get_value("last_name"), new["last_name"])
        self.assertEqual(self.candidate_page.get_value("contact"), new["contact"])

    # REC15 - Shortlist ứng viên
    def test_rec15_shortlist_candidate(self):
        self._create_candidate()
        cfg = DATA["shortlist"]
        done = self.candidate_page.shortlist(cfg["notes"], "Successfully")
        ok = self.candidate_page.wait_status_contains(cfg["expected_status"])
        self.screenshot("REC15_Shortlist_Candidate")

        self.assertTrue(done, "Không thấy thông báo 'Successfully ...' sau khi Shortlist")
        self.assertTrue(ok, f"Trạng thái không phải '{cfg['expected_status']}'")

    # REC17 - Tạo vị trí tuyển dụng
    def test_rec17_create_vacancy(self):
        data = load("recruitment_data")["vacancy_valid"]
        self.vacancy_page.create_vacancy(data)
        self.vacancy_page.wait_saved()
        self.screenshot("REC17_Create_Vacancy")

        self.assertEqual(self.vacancy_page.get_name(), data["name"])

    # REC18 - Bỏ trống tên vị trí
    def test_rec18_vacancy_blank_name(self):
        data = DATA["vacancy_blank_name"]
        self.vacancy_page.create_vacancy(data)
        error = self.vacancy_page.get_name_error()
        self.screenshot("REC18_Vacancy_Blank_Name")

        self.assertEqual(error, data["error_message"])
        self.assertTrue(self.vacancy_page.is_still_on_add_form(),
                        "Vacancy không có tên nhưng vẫn được lưu")


if __name__ == "__main__":
    run_with_html_report("Recruitment_Test_Report", "OrangeHRM Recruitment POM Automation Report")
