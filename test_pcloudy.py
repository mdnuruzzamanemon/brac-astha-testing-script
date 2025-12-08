import time
import os
from datetime import datetime
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput

def handle_permissions(driver):
    try:
        perm_btn = WebDriverWait(driver, 1).until(
            EC.element_to_be_clickable((AppiumBy.XPATH, 
                "//android.widget.Button[@text='While using the app' or @text='Allow' or contains(@resource-id, 'permission_allow_foreground_only_button')]"))
        )
        print(">> Permission popup detected! Clicking Allow...")
        perm_btn.click()
        time.sleep(1) 
    except:
        pass

def tap_at_coordinates(driver, x, y):
    print(f"   > Tapping at ({x}, {y})...")
    actions = ActionChains(driver)
    actions.w3c_actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, "touch"))
    actions.w3c_actions.pointer_action.move_to_location(x, y)
    actions.w3c_actions.pointer_action.pointer_down()
    actions.w3c_actions.pointer_action.pause(0.1) 
    actions.w3c_actions.pointer_action.pointer_up()
    actions.perform()

def run_pcloudy_test():
    print("--- Configuring Test ---")
    options = UiAutomator2Options()
    
    options.set_capability("platformName", "Android")
    options.set_capability("appium:automationName", "uiautomator2")
    options.set_capability("appium:newCommandTimeout", 600)
    options.set_capability("appium:launchTimeout", 90000)
    options.set_capability("appium:appPackage", "com.bracbank.asthapuat")
    options.set_capability("appium:appActivity", "com.bracbank.asthapuat.MainActivity")
    
    pcloudy_options = {
        "pCloudy_Username": "nuruzzaman.emon@globalitsl.com",
        "pCloudy_ApiKey": "s756khs5dzbk6q2vwrz9t547",
        "pCloudy_DurationInMinutes": 10,
        "pCloudy_DeviceFullName":"SAMSUNG_GalaxyZFlip_Android_15.0.0_523f3",
        "pCloudy_ApplicationName": "PUATBRACBANKAsthav469.apk",
        "pCloudy_WildNet": False,
        "pCloudy_EnableVideo": True,
        "pCloudy_EnablePerformanceData": True,
        "pCloudy_EnableDeviceLogs": True,
        "appiumVersion": "1.22.0"
    }
    
    options.set_capability("pcloudy:options", pcloudy_options)
    url = "https://device.pcloudy.com/appiumcloud/wd/hub"

    driver = None

    try:
        print("Initializing Driver...")
        driver = webdriver.Remote(url, options=options)
        print(">>> SUCCESS! Driver Initialized.")
        
        wait = WebDriverWait(driver, 25)
        time.sleep(3) 

        # ---------------------------------------------------------
        # STEP 1: Enter Username & Password
        # ---------------------------------------------------------
        handle_permissions(driver) 

        print("Entering Username...")
        username_el = wait.until(EC.presence_of_element_located(
            (AppiumBy.XPATH, '//android.widget.EditText[@resource-id="username"]')
        ))
        username_el.click()
        username_el.send_keys("Sayma2023")

        print("Entering Password...")
        password_el = driver.find_element(AppiumBy.XPATH, '//android.widget.EditText[@resource-id="password"]')
        password_el.click()
        password_el.send_keys("Brac@2025")
        
        # Safe to hide keyboard here (not a popup)
        driver.hide_keyboard()

        # ---------------------------------------------------------
        # STEP 2: Click Login Button 
        # ---------------------------------------------------------
        handle_permissions(driver) 

        print("Clicking Login Button...")
        login_btn = driver.find_element(AppiumBy.XPATH, '//android.view.View[@resource-id="login"]')
        login_btn.click()

        # ---------------------------------------------------------
        # STEP 3: Checkbox & Proceed
        # ---------------------------------------------------------
        print("Waiting for Terms Checkbox Screen...")
        time.sleep(5) 
        handle_permissions(driver)

        # Locate Checkbox for Left-Side Tap
        checkbox_xpath = '//android.widget.CheckBox[@resource-id="newDeviceAlertTandC"]'
        checkbox = wait.until(EC.presence_of_element_located((AppiumBy.XPATH, checkbox_xpath)))
        
        location = checkbox.location
        size = checkbox.size
        center_y = int(location['y'] + (size['height'] / 2))
        left_side_x = int(location['x'] + 50) 
        print(f"Checkbox Left-Side Target: ({left_side_x}, {center_y})")

        print("--- Attempting Left-Side Tap on Checkbox ---")
        tap_at_coordinates(driver, left_side_x, center_y)
        time.sleep(2)

        checkbox_refreshed = driver.find_element(AppiumBy.XPATH, checkbox_xpath)
        if checkbox_refreshed.get_attribute("focused") == 'true':
            print(">>> SUCCESS! Checkbox is focused/checked.")
        else:
            print("!!! WARNING: Checkbox focus check failed. Attempting to proceed anyway.")

        print("Clicking Proceed...")
        proceed_btn = driver.find_element(AppiumBy.XPATH, '//android.widget.Button[@resource-id="newDeviceAlert_ProceedBtn"]')
        proceed_btn.click()
        print("Proceed button clicked.")

        # ---------------------------------------------------------
        # STEP 4: 6-Digit OTP Entry
        # ---------------------------------------------------------
        print("Waiting for OTP Screen to load...")
        handle_permissions(driver) 

        wait.until(EC.presence_of_element_located((AppiumBy.XPATH, '//android.widget.EditText[@resource-id="otp1"]')))
        print(">> OTP Screen Loaded Successfully!")

        otp_full_code = datetime.now().strftime("%d%m%y")
        print(f"Generated OTP: {otp_full_code}")

        for i in range(6):
            digit = otp_full_code[i]
            box_number = i + 1
            xpath = f'//android.widget.EditText[@resource-id="otp{box_number}"]'
            print(f"Inputting '{digit}' into box {box_number}...")
            otp_box = driver.find_element(AppiumBy.XPATH, xpath)
            otp_box.send_keys(digit)
        
        # --- CRITICAL FIX: DO NOT CALL HIDE_KEYBOARD HERE ---
        # Instead, we press the 'Enter' key on the keypad.
        # This often submits the OTP or closes the keyboard safely without closing the popup.
        print("Pressing ENTER key (Safe Keyboard Close)...")
        driver.press_keycode(66) # 66 is Android KeyCode for ENTER
        time.sleep(2)

        # ---------------------------------------------------------
        # STEP 5: Verify OTP
        # ---------------------------------------------------------
        handle_permissions(driver) 

        print("Looking for Verify Button...")
        verify_xpath = '//android.widget.Button[@resource-id="devicebinding_verify_btn"]'
        
        try:
            verify_btn = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH, verify_xpath)))
            verify_btn.click()
            print(">>> SUCCESS: Clicked Verify Button!")
        except Exception as e:
            print(f"Verify button click failed: {e}")
            print("Attempting to press Enter one more time...")
            driver.press_keycode(66) 

        time.sleep(5) 

        # ---------------------------------------------------------
        # STEP 6: Screenshot
        # ---------------------------------------------------------
        capture_screenshot(driver)

    except Exception as e:
        print(f"\nAn error occurred: {e}")
        if driver:
            capture_screenshot(driver)

    finally:
        if driver:
            print("Quitting Driver...")
            driver.quit()

def capture_screenshot(driver):
    folder_name = "screenshots"
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)
    
    timestamp = datetime.now().strftime("%d-%b-%Y__%I_%M_%S%p")
    file_name = f"{folder_name}/Screenshot_{timestamp}.png"
    try:
        driver.save_screenshot(file_name)
        print(f"Screenshot saved: {file_name}")
    except:
        print("Failed to save screenshot.")

if __name__ == "__main__":
    run_pcloudy_test()