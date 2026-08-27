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
    username = wait.until(
        EC.visibility_of_element_located((By.ID, "username"))
    )
    password = wait.until(
        EC.visibility_of_element_located((By.ID, "password"))
    )
    username.clear()
    password.clear()
    username.send_keys(USERNAME)
    password.send_keys(PASSWORD)
    password.send_keys(Keys.RETURN)
    wait.until(lambda d: "/dashboard" in d.current_url)
    print("[PASS] Login successful")

try:
    print("\n===== NEW QUOTATION AUTOMATION =====")
    # Login
    login()
    # Open New Quotation
    driver.get(BASE_URL + "/quotations/new")
    wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//button[@role='combobox']")
        )
    )
    print("[PASS] New Quotation page opened")

    # 1. Select Customer
    customer_box = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//label[contains(normalize-space(),'Customer')]/following::button[@role='combobox'][1]"
                " | //button[@role='combobox'][1]"
            )
        )
    )
    driver.execute_script(
        "arguments[0].click();",
        customer_box
    )
    time.sleep(1)
    options = driver.find_elements(
        By.XPATH,
        "//*[@role='option']"
    )
    if options:
        options[0].click()
        print("[PASS] Customer selected")
    else:
        print("[WARNING] No customer option found")

    # 2. Click Add Item
    add_item = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//button[normalize-space()='Add item']"
            )
        )
    )
    driver.execute_script(
        "arguments[0].click();",
        add_item
    )
    print("[PASS] Add item clicked")
    time.sleep(1)

    # 3. Add Product
    add_product = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//div[@role='dialog']//button[.//span[normalize-space()='Automation Test Product']]"
            )
        )
    )
    driver.execute_script(
        "arguments[0].click();",
        add_product
    )
    print("[PASS] Product added")

    # 4. Click Done
    done_button = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//div[@role='dialog']//button[normalize-space()='Done']"
            )
        )
    )
    driver.execute_script(
        "arguments[0].click();",
        done_button
    )
    print("[PASS] Done clicked")
    time.sleep(1)

    # 5. Save Quotation
    save_button = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//button[@data-shortcut='save' or contains(normalize-space(),'Save draft')]"
            )
        )
    )
    driver.execute_script(
        "arguments[0].click();",
        save_button
    )
    print("[PASS] Quotation saved")
    time.sleep(2)
    driver.save_screenshot("quotation_result.png")
    print("[PASS] NEW QUOTATION AUTOMATION COMPLETED")

except Exception as e:
    print("[FAIL]", e)
    driver.save_screenshot("quotation_error.png")

finally:
    driver.quit()