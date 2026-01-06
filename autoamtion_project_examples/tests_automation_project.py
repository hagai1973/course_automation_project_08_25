import pytest
import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common import TimeoutException, NoSuchElementException


logger = logging.getLogger(__name__)


@pytest.fixture(scope="module")
def driver_setup():
    """
    Pytest fixture that sets up and tears down a Chrome WebDriver instance.

    This fixture initializes a Chrome browser, maximizes the window, creates
    a WebDriverWait object with a 10-second timeout, and navigates to the
    automationexercise.com login page.

    Yields:
        tuple: A tuple containing:
            - driver (WebDriver): The Chrome WebDriver instance
            - wait (WebDriverWait): WebDriverWait object for explicit waits

    Teardown:
        Automatically quits the driver after the test completes.
    """
    logger.info("This is the fixture setup for driver")
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)
    driver.get("https://automationexercise.com/login")
    yield driver, wait
    driver.quit()


@pytest.mark.sanity
@pytest.mark.order(1)
def test_login_valid_credentials(driver_setup):
    """
    Test successful login with valid credentials.

    This test verifies that a user can log in to the automationexercise.com
    website using valid email and password credentials, and that the user's
    name is correctly displayed after successful authentication.

    Args:
        driver_setup: Pytest fixture providing WebDriver and WebDriverWait instances

    Test Steps:
        1. Locate the email and password input fields
        2. Enter valid credentials
        3. Submit the login form
        4. Verify the user's name is displayed in the header

    Expected Result:
        The user's full name "Hagai Tregerman" should be visible in the header
        after successful login.

    Raises:
        AssertionError: If the displayed username doesn't match expected value
        pytest.fail: If TimeoutException or NoSuchElementException occurs
    """
    driver, wait = driver_setup
    try:
        logger.info("Locate username and password fields")

        username_field = wait.until(EC.presence_of_element_located((By.NAME, "email")))
        password_field = wait.until(EC.presence_of_element_located((By.NAME, "password")))

        # Enter valid credentials
        username_field.send_keys("hagai.tregerman@gmail.com")
        password_field.send_keys("KMsuTYNyY@Q5y")
        password_field.send_keys(Keys.RETURN)

        # Verify successful login by checking for a user name element
        user_login = wait.until(EC.presence_of_element_located((By.XPATH, "//header[@id='header']//a//b")))
        assert user_login.text == "Hagai Tregerman", "User name does not match; login may have failed."
    except (TimeoutException, NoSuchElementException) as e:
        logger.error(f"Test failed due to an unexpected error: {e}")
        pytest.fail(f"Test failed due to an unexpected error: {e}")



@pytest.mark.sanity
@pytest.mark.order(2)
def test_logout(driver_setup):
    """
    Test successful logout after being logged in.

    This test verifies that a user can log out from the automationexercise.com
    website and is redirected to the login page.

    Args:
        driver_setup: Pytest fixture providing WebDriver and WebDriverWait instances

    Test Steps:
        1. Locate and click the logout button
        2. Verify redirection to the login page

    Expected Result:
        User should be redirected to the login page after logout.

    Raises:
        pytest.fail: If TimeoutException or NoSuchElementException occurs
    """
    driver, wait = driver_setup
    try:
        # Locate and click the logout button
        logout_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='/logout']")))
        logout_button.click()

        # Verify redirection to login page
        wait.until(EC.url_contains("/login"))
        assert "/login" in driver.current_url, "Failed to redirect to login page after logout"
    except (TimeoutException, NoSuchElementException) as e:
        pytest.fail(f"Test failed due to an unexpected error: {e}")


if __name__ == "__main__":
    print("This is a placeholder for automation project examples tests.")