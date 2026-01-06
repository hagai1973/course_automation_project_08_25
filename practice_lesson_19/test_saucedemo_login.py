import pytest
from selenium import webdriver
from selenium.common import TimeoutException, NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options


@pytest.mark.sanity
def test_saucedemo_login_valid_credentials():
    """
        Test login functionality on
        saucedemo.com with valid credentials.
    """
    # chrome_options = Options()
    # chrome_options.add_argument("--headless")
    # driver = webdriver.Chrome(options=chrome_options) # driver = browser.Chrome() headless
    driver = webdriver.Chrome() # driver = browser.Chrome()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    wait = WebDriverWait(driver, 10)
    try:
        # Locate username, password fields and login button
        username_field = wait.until(EC.presence_of_element_located((By.ID, "user-name")))
        password_field = wait.until(EC.presence_of_element_located((By.ID, "password")))
        login_button =   wait.until(EC.element_to_be_clickable((By.ID, "login-button")))

        # Enter valid credentials
        username_field.send_keys("standard_user")
        password_field.send_keys("secret_sauce")
        login_button.click()

        # Verify successful login by checking for a product page element
        product_title = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "title")))
        assert product_title.text == "Products", "Login may have failed; 'Products' title not found."

    except Exception(TimeoutException, NoSuchElementException) as e:
        pytest.fail(f"Test failed due to an unexpected error: {e}")
    finally:
        driver.quit()


if __name__     == "__main__":
    pytest.main()