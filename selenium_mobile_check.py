# selenium_mobile_check.py
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time
import os

# Emulate iPhone X
mobile_emulation = {"deviceName": "iPhone X"}
options = webdriver.ChromeOptions()
options.add_experimental_option("mobileEmulation", mobile_emulation)
options.add_argument("--headless=new")   # remove if you want to see browser UI
options.add_argument("--no-sandbox")
options.add_argument("--disable-gpu")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
driver.set_window_size(375, 812)
os.makedirs("screenshots", exist_ok=True)

try:
    driver.get("https://spreeai.com/")
    time.sleep(3)
    driver.save_screenshot("screenshots/selenium_home_mobile.png")
    print("✅ Homepage screenshot saved")

    # --- Hamburger Menu ---
    try:
        menu = driver.find_element(By.CSS_SELECTOR, "button[aria-label='Open Navigation Menu']")
        menu.click()
        time.sleep(1)
        driver.save_screenshot("screenshots/selenium_nav_open.png")
        print("✅ Hamburger menu clicked and screenshot saved")
    except Exception as e:
        print("⚠️ Menu not found or not clickable:", e)

    # --- CTA Buttons ---
    cta_selectors = [
        "a[href='/partner-with-us']",    # Partner Access CTA
        "a[href*='signup']",
        "a[href*='sign-up']",
        "button._primaryContained_vpw44_4"
    ]

    found_cta = False
    for sel in cta_selectors:
        try:
            el = driver.find_element(By.CSS_SELECTOR, sel)
            print("✅ Found CTA with selector:", sel)
            el.screenshot(f"screenshots/selenium_cta_{sel.replace('/', '_').replace('*','')}.png")
            found_cta = True
            break
        except:
            pass
    if not found_cta:
        print("⚠️ No CTA found with given selectors. Please update manually.")

finally:
    driver.quit()
