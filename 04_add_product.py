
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
    print("\n===== ADD PRODUCT AUTOMATION =====")
    login()
    driver.get(BASE_URL + "/products/new")
    wait.until(EC.url_contains("/products/new"))
    print("[PASS] New Product page opened")

    inputs = wait.until(EC.presence_of_all_elements_located(
        (By.CSS_SELECTOR, "input:not([type='hidden'])")
    ))
    visible = [x for x in inputs if x.is_displayed() and x.is_enabled()]

    if len(visible) >= 2:
        visible[0].clear()
        visible[0].send_keys("SEL-TEST-001")
        visible[1].clear()
        visible[1].send_keys("Selenium Test Product")
        print("[PASS] Product information entered")

    buttons = driver.find_elements(By.XPATH,
        "//button[contains(normalize-space(),'Save') or contains(normalize-space(),'Create')]")
    if buttons:
        driver.execute_script("arguments[0].click();", buttons[0])
        print("[PASS] Save Product clicked")
    else:
        print("[FAIL] Product save button not found")

    time.sleep(2)
    driver.save_screenshot("product_result.png")
except Exception as e:
    print("[FAIL]", e)
    driver.save_screenshot("product_error.png")
finally:
    driver.quit()
