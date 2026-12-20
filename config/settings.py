"""Cấu hình chung. Có thể ghi đè bằng biến môi trường, ví dụ:
    HEADLESS=1 pytest
"""
import os

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

BASE_URL = os.getenv("BASE_URL", "https://opensource-demo.orangehrmlive.com/web/index.php")
LOGIN_URL = BASE_URL + "/auth/login"

# Tài khoản đăng nhập (đổi tại đây hoặc bằng biến môi trường)
USERNAME = os.getenv("OHRM_USER", "Admin")
PASSWORD = os.getenv("OHRM_PASS", "admin123")

HEADLESS = os.getenv("HEADLESS", "0") == "1"
TIMEOUT = int(os.getenv("TIMEOUT", "20"))   # giây, dùng cho explicit wait

SCREENSHOT_DIR = os.path.join(ROOT_DIR, "screenshots")
REPORT_DIR = os.path.join(ROOT_DIR, "reports")
