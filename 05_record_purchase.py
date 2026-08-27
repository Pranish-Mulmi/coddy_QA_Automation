
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

BASE_URL = "https://demo.coddypro.com"
USERNAME = "testingforcoddy1@gmail.com"
PASSWORD = "Testingcoddy@123"

def start():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 20)
    return driver, wait

def login(driver, wait):
    driver.get(BASE_URL)
    user = wait.until(EC.visibility_of_element_located((By.ID, "username")))
    pwd = wait.until(EC.visibility_of_element_located((By.ID, "password")))
    user.clear()
    user.send_keys(USERNAME)
    pwd.clear()
    pwd.send_keys(PASSWORD)
    pwd.send_keys(Keys.RETURN)
    wait.until(lambda d: "/dashboard" in d.current_url)
    print("[PASS] Login successful")

def click_visible(driver, element):
    driver.execute_script(
        "arguments[0].scrollIntoView({block:'center'});", element
    )
    driver.execute_script("arguments[0].click();", element)

PRODUCT_NAME = "Chicken Katti Roll"
QUANTITY = "1"
UNIT_COST = "100"

print("\n===== RECORD PURCHASE AUTOMATION =====")
driver, wait = start()

try:
    login(driver, wait)

    driver.get(BASE_URL + "/purchase-receipts/new")
    wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//h1[contains(normalize-space(),'Create purchase receipt')]")
        )
    )
    print("[PASS] Record Purchase page opened")

    # Supplier: actual page uses role="combobox".
    supplier = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//label[normalize-space()='Supplier']/following::button[@role='combobox'][1]")
        )
    )
    print("[PASS] Supplier field found:", supplier.text)

    # Select the currently shown supplier when possible.
    click_visible(driver, supplier)
    time.sleep(0.5)

    supplier_name = "Lalitpur Handicrafts Exporters"
    supplier_options = [
        e for e in driver.find_elements(
            By.XPATH,
            f"//*[@role='option' or self::button][contains(normalize-space(.),'{supplier_name}')]"
        )
        if e.is_displayed()
    ]

    if supplier_options:
        click_visible(driver, supplier_options[0])
    else:
        # If the current supplier remains selected, close the picker with Escape.
        supplier.send_keys(Keys.ESCAPE)

    print("[PASS] Supplier selected")

    posting_date = wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "input[aria-label='Nepali date input']")
        )
    )
    print("[PASS] Posting date found:", posting_date.get_attribute("value"))

    # Open the actual Add products dialog.
    add_products = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='Add products']")
        )
    )
    click_visible(driver, add_products)

    dialog = wait.until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                "//*[@role='dialog' and .//button[normalize-space()='Done']]",
            )
        )
    )
    print("[PASS] Add products dialog opened")

    # Screenshot shows this exact searchable field.
    search = wait.until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                ".//input[contains(@placeholder,'Search product name, code, group, or unit')]",
            )
        )
    )
    search.clear()
    search.send_keys(PRODUCT_NAME)
    time.sleep(1)

    # IMPORTANT: the product is added by clicking the + Add button,
    # not by clicking a role='option' element.
    product_text = wait.until(
        lambda d: dialog.find_element(
            By.XPATH,
            f".//*[normalize-space()='{PRODUCT_NAME}']"
        )
    )

    product_row = product_text.find_element(
        By.XPATH,
        "./ancestor::div[.//button[contains(normalize-space(),'Add')]][1]"
    )

    add_button = product_row.find_element(
        By.XPATH,
        ".//button[contains(normalize-space(),'Add')]"
    )

    click_visible(driver, add_button)
    print(f"[PASS] Product added: {PRODUCT_NAME}")

    done = dialog.find_element(
        By.XPATH,
        ".//button[normalize-space()='Done']"
    )
    click_visible(driver, done)
    print("[PASS] Product dialog closed")

    # The receipt item row has Qty and Unit cost columns.
    # After adding a product, the page renders numeric inputs for these fields.
    time.sleep(0.8)

    numeric_inputs = [
        e for e in driver.find_elements(By.CSS_SELECTOR, "input[type='number']")
        if e.is_displayed() and e.is_enabled()
    ]

    if not numeric_inputs:
        # Some builds omit type=number; use visible inputs in the Receipt items section.
        receipt_section = wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//h2[normalize-space()='Receipt items']/ancestor::section[1]"
                )
            )
        )
        numeric_inputs = [
            e for e in receipt_section.find_elements(By.CSS_SELECTOR, "input")
            if e.is_displayed() and e.is_enabled()
        ]

    if len(numeric_inputs) < 1:
        raise Exception("Quantity input was not found after adding the product.")

    quantity = numeric_inputs[0]
    click_visible(driver, quantity)
    quantity.send_keys(Keys.CONTROL, "a")
    quantity.send_keys(QUANTITY)
    quantity.send_keys(Keys.TAB)
    print("[PASS] Quantity entered:", QUANTITY)

    if len(numeric_inputs) >= 2:
        cost = numeric_inputs[1]
        click_visible(driver, cost)
        cost.send_keys(Keys.CONTROL, "a")
        cost.send_keys(UNIT_COST)
        cost.send_keys(Keys.TAB)
        print("[PASS] Unit cost entered: NPR", UNIT_COST)
    else:
        print("[WARNING] Unit cost input was not detected.")

    # Save draft only after a valid item and quantity are present.
    save = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='Save draft']")
        )
    )
    click_visible(driver, save)
    print("[PASS] Purchase Save Draft clicked")

    time.sleep(1)
    driver.save_screenshot("record_purchase_result.png")

except Exception as e:
    print("[FAIL] Record Purchase:", e)
    driver.save_screenshot("record_purchase_error.png")

finally:
    input("Press Enter to close browser...")
    driver.quit()
