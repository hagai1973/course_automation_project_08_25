import pytest
from selenium import webdriver
from selenium.common import TimeoutException, NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="function")
def setup_browser():
    driver = webdriver.Chrome()  # driver = browser.Chrome()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    wait = WebDriverWait(driver, 10)
    yield driver, wait
    driver.quit()

@pytest.fixture(scope="function")
def setup_login(setup_browser):
    driver, wait = setup_browser
    # Locate username, password fields and login button
    username_field = wait.until(EC.presence_of_element_located((By.ID, "user-name")))
    password_field = wait.until(EC.presence_of_element_located((By.ID, "password")))
    login_button = wait.until(EC.element_to_be_clickable((By.ID, "login-button")))
    # Enter valid credentials
    username_field.send_keys("standard_user")
    password_field.send_keys("secret_sauce")
    login_button.click()
    yield driver, wait


@pytest.mark.sanity
def test_saucedemo_add_to_cart(setup_login):
    """
        Test adding product to cart and validate the cart badge
        on saucedemo.com after logging in with valid credentials.
    """
    try:
        driver, wait = setup_login
        add_to_cart_button = wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack")))
        add_to_cart_button.click()

        # Verify item is added to cart
        cart_badge = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "span[data-test='shopping-cart-badge']")))
        assert cart_badge.is_displayed(), "Item was not added to cart; cart badge not found."

    except Exception(TimeoutException, NoSuchElementException) as e:
        pytest.fail(f"Test failed due to an unexpected error: {e}")
    finally:
        driver.quit()


if __name__     == "__main__":
    pytest.main()