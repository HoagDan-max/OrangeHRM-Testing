"""Chạy cả 15 test case và xuất 1 báo cáo HTML duy nhất vào thư mục reports/.
Lệnh:  py run_all.py
"""
import unittest

import HtmlTestRunner

from config import settings
from tests.test_directory import DirectoryTest
from tests.test_recruitment import RecruitmentTest

if __name__ == "__main__":
    loader = unittest.defaultTestLoader
    suite = unittest.TestSuite()
    suite.addTests(loader.loadTestsFromTestCase(RecruitmentTest))
    suite.addTests(loader.loadTestsFromTestCase(DirectoryTest))

    runner = HtmlTestRunner.HTMLTestRunner(
        output=settings.REPORT_DIR,
        report_name="OrangeHRM_Test_Report",
        report_title="OrangeHRM Recruitment & Directory Automation Report",
        combine_reports=True,
        verbosity=2,
    )
    runner.run(suite)
