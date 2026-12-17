import pytest
from selenium.webdriver.common.by import By

BASE_URL = "https://www.saucedemo.com/"


@pytest.mark.selenium
def test_valid_login_selenium(selenium_driver):
    selenium_driver.get(BASE_URL)
    selenium_driver.find_element(By.ID, "user-name").send_keys("standard_user")
    selenium_driver.find_element(By.ID, "password").send_keys("secret_sauce")
    selenium_driver.find_element(By.ID, "login-button").click()

    assert "inventory.html" in selenium_driver.current_url


@pytest.mark.selenium
def test_locked_user_error_selenium(selenium_driver):
    selenium_driver.get(BASE_URL)
    selenium_driver.find_element(By.ID, "user-name").send_keys("locked_out_user")
    selenium_driver.find_element(By.ID, "password").send_keys("secret_sauce")
    selenium_driver.find_element(By.ID, "login-button").click()

    error_text = selenium_driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    assert "locked out" in error_text.lower()
