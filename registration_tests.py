from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time

# Test Case 3: Registration with Invalid Email Format
try:
    # Start browser
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://invu.ge")

    wait = WebDriverWait(driver, 10)

    # 1. Click Sign Up button
    sign_up_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'რეგისტრაცია')]"))
    )
    sign_up_button.click()
    print("✅ 'Sign Up' clicked successfully.")

    # 2. Fill in registration form fields
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@id='firstName']"))).send_keys("Data")
    driver.find_element(By.XPATH, "//input[@id='lastName']").send_keys("Saginadze")
    driver.find_element(By.XPATH, "//input[@id='email']").send_keys("datasaginadze12@gmail")  # invalid email
    driver.find_element(By.XPATH, "//input[@id='password']").send_keys("testpassword")
    driver.find_element(By.XPATH, "//input[@id='confirmPassword']").send_keys("testpassword")

    # 3. Click Create Account
    create_account_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Create Account']"))
    )
    create_account_button.click()
    print("✅ 'Create Account' clicked successfully.")

    # 4. Validate error message
    try:
        error_message = wait.until(
            EC.visibility_of_element_located((By.XPATH, "//span[@class='text-red-700 text-sm']"))
        )
        if "Invalid email" in error_message.text:
            print("✅ Test Passed: Error message displayed ->", error_message.text)
        else:
            print("⚠️ Test Failed: Unexpected error message ->", error_message.text)
    except TimeoutException:
        print("❌ Test Failed: No error message appeared.")

except (NoSuchElementException, TimeoutException) as e:
    print(f"⚠️ Test encountered an error: {e}")

finally:
    time.sleep(3)
    driver.quit()
