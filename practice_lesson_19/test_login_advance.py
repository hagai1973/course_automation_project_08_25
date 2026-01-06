import pytest
from selenium import webdriver
from selenium.common import TimeoutException, NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture(scope="function")
def driver_setup():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)
    yield driver, wait
    driver.quit()

@pytest.fixture(scope="function")
def go_to_home(driver_setup):
    driver, wait = driver_setup
    driver.get("https://practice.expandtesting.com/login")
    yield driver, wait


@pytest.mark.sanity
def test_login_valid_credentials(go_to_home, driver_setup):
    # setup WebDriver
    driver, wait = go_to_home

    try:
        # Locate username and password fields
        username_field = wait.until(EC.presence_of_element_located((By.NAME, "username")))
        password_field = wait.until(EC.presence_of_element_located((By.NAME, "password")))

        # Enter valid credentials
        username_field.send_keys("practice")
        password_field.send_keys("SuperSecretPassword!")
        password_field.send_keys(Keys.RETURN)

        # Verify successful login by checking for a logout button or user profile element
        logout_button = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "a[href='/logout']")))
        assert logout_button.is_displayed(), "Logout button not found; login may have failed."
        logout_button.click()
    except (TimeoutException, NoSuchElementException) as e:
        pytest.fail(f"Test failed due to an unexpected error: {e}")


@pytest.mark.sanity
def test_login_invalid_credentials(go_to_home):
    # setup WebDriver
    driver, wait = go_to_home
    try:
        # Locate username and password fields
        username_field = wait.until(EC.presence_of_element_located((By.NAME, "username")))
        password_field = wait.until(EC.presence_of_element_located((By.NAME, "password")))

        # Enter valid credentials
        username_field.send_keys("practice")
        password_field.send_keys("incorrect_password!")
        password_field.send_keys(Keys.RETURN)

        # Verify successful login by checking for a logout button or user profile element
        error_msg = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@role='alert']//b[normalize-space()='Your password is invalid!']")))
        assert error_msg.is_displayed(), "login error message not found; login may have succeeded unexpectedly."
    except (TimeoutException, NoSuchElementException) as e:
        pytest.fail(f"Test failed due to an unexpected error: {e}")



if __name__ == "__main__":
    pytest.main()