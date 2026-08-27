
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

BASE_URL = "https://demo.coddypro.com"
USERNAME = "testingforcoddy1@gmail.com"
PASSWORD = "Testingcoddy@123"

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 20)

def login():
    driver.get(BASE_URL)
    username = wait.until(EC.visibility_of_element_located((By.ID, "username")))
    password = wait.until(EC.visibility_of_element_located((By.ID, "password")))
    username.clear()
    password.clear()
    username.send_keys(USERNAME)
    password.send_keys(PASSWORD)
    password.send_keys(Keys.RETURN)
    wait.until(lambda d: "/dashboard" in d.current_url)
    print("[PASS] Login successful")

def click_text(text, timeout=15):
    el = WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable((By.XPATH, f"//button[normalize-space()='{text}']"))
    )
    driver.execute_script("arguments[0].click();", el)
    return el

try:
    print("\n===== ADD CUSTOMER AUTOMATION =====")
    login()
    driver.get(BASE_URL + "/clients/new")
    wait.until(EC.url_contains("/clients/new"))
    print("[PASS] Add Customer page opened")

    inputs = wait.until(EC.presence_of_all_elements_located(
        (By.CSS_SELECTOR, "input:not([type='hidden'])")
    ))
    visible = [x for x in inputs if x.is_displayed() and x.is_enabled()]
    values = ["Selenium Test Customer", "selenium.customer@example.com", "9800000001"]

    for field, value in zip(visible, values):
        field.clear()
        field.send_keys(value)

    print("[PASS] Customer information entered")

    save = wait.until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "button[form='customer-form']")
    ))
    driver.execute_script("arguments[0].click();", save)
    print("[PASS] Save Customer clicked")
    time.sleep(2)
    driver.save_screenshot("customer_result.png")
except Exception as e:
    print("[FAIL]", e)
    driver.save_screenshot("customer_error.png")
finally:
    driver.quit()
