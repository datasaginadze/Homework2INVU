from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://invu.ge")

wait = WebDriverWait(driver, 20)

# Click the login link
login_link = wait.until(EC.element_to_be_clickable((By.XPATH, '//a[@href="/login"]')))
login_link.click()

# Enter email and password
wait.until(EC.presence_of_element_located((By.ID, "email"))).send_keys("datasaginadze@yahoo.com")
driver.find_element(By.ID, "password").send_keys("123456")

# Click the submit button
submit_button = wait.until(EC.element_to_be_clickable((By.XPATH, '//button[@type="submit"]')))
submit_button.click()

# Wait for Templates link and click it
templates_link = wait.until(EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, "Template")))
templates_link.click()

# Choose any template
template_item = wait.until(EC.element_to_be_clickable((By.XPATH, '//div[contains(@class, "w-full h-full flex items-center justify-center p-2 sm:p-4")]')))
template_item.click()

# Fill in basic info
inputs = wait.until(EC.presence_of_all_elements_located((By.XPATH, '//input[contains(@class, "w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent text-base")]')))
inputs[0].send_keys("Adam & Eve")
inputs[1].send_keys("14.12.2026")

# Scroll down to the "მოსაწვევის შექმნა" button
create_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'მოსაწვევის შექმნა')]")))
driver.execute_script("arguments[0].scrollIntoView(true);", create_btn)
time.sleep(1)

# Click the button
create_btn.click()

# Validate the preview page loads (e.g., wait for specific element)
wait.until(EC.presence_of_element_located((By.XPATH, "//h1[contains(text(),'მოსაწვევი')]")))

print("✅ Invitation creation test passed successfully!")

time.sleep(5)
driver.quit()
