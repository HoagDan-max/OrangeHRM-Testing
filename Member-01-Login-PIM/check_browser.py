
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.maximize_window()

    driver.get(
        "https://opensource-demo.orangehrmlive.com"
    )

    WebDriverWait(driver, 30).until(
        EC.visibility_of_element_located(
            (By.NAME, "username")
        )
    )

    print("Website title:", driver.title)
    print("Current URL:", driver.current_url)
    print("SUCCESS: Selenium WebDriver is working!")

    input("Press Enter to close the browser...")

finally:
    driver.quit()
