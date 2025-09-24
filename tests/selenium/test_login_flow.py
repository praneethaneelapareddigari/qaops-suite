# Example Selenium test skeleton
# Requires: a running WebDriver (e.g., chromedriver) and a target URL.
import os, time, pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

TARGET_URL = os.getenv("UI_URL", "https://example.org")

@pytest.mark.skip(reason="Provide WebDriver path and remove skip to run locally")
def test_login_flow():
    driver = webdriver.Chrome()
    try:
        driver.get(TARGET_URL)
        time.sleep(1)
        assert "Example" in driver.title
    finally:
        driver.quit()
