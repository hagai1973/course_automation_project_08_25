import time
from selenium import webdriver

# Create a new instance of the Chrome driver
driver = webdriver.Chrome()

# Open the practice test login page
driver.get("https://practicetestautomation.com/practice-test-login/")
# Maximize the browser window
driver.maximize_window()
# Print the title and URL of the page
print(driver.title)
# Print the current URL
print(driver.current_url)

# Sleep for 2 seconds
time.sleep(2)

driver.find_element("name", "username").click()
driver.find_element("id", "submit").click()

# Close the browser
time.sleep(5)
driver.quit()