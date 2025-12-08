from appium import webdriver
from appium.options.android import UiAutomator2Options

def test_chrome_connection():
    print("--- STARTING CHROME SANITY CHECK ---")
    options = UiAutomator2Options()
    
    # Standard Capabilities
    options.set_capability("platformName", "Android")
    options.set_capability("appium:automationName", "uiautomator2")
    options.set_capability("appium:newCommandTimeout", 600)
    options.set_capability("appium:launchTimeout", 90000)
    
    # --- KEY CHANGE: WE ARE NOT INSTALLING AN APP ---
    # We are just opening the Browser
    options.set_capability("browserName", "Chrome")
    
    # pCloudy Options
    pcloudy_options = {
        "pCloudy_Username": "nuruzzaman.emon@globalitsl.com",
        "pCloudy_ApiKey": "s756khs5dzbk6q2vwrz9t547",
        "pCloudy_DurationInMinutes": 10,
        "pCloudy_DeviceManufacturer": "SAMSUNG",
        "pCloudy_DeviceVersion": "13.0.0", 
        "pCloudy_WildNet": False,
        "pCloudy_EnableVideo": True,
        "pCloudy_EnableDeviceLogs": True,
        "appiumVersion": "2.0.0"
    }
    
    options.set_capability("pcloudy:options", pcloudy_options)

    url = "https://device.pcloudy.com/appiumcloud/wd/hub"

    driver = None
    try:
        print(f"Attempting to connect to pCloudy URL: {url}")
        driver = webdriver.Remote(url, options=options)
        print("\n>>> SUCCESS! Connected to a device.")
        print(f">>> Session ID: {driver.session_id}")
        print(">>> The API Key and Device settings are CORRECT.")
        print(">>> The issue is definitely with your APK Name or App Package.")
        
    except Exception as e:
        print("\n!!! FAILURE !!!")
        print(f"Error: {e}")
        print("\n>>> CONCLUSION: The issue is your API Key, Server URL, or Account credits.")

    finally:
        if driver:
            driver.quit()

if __name__ == "__main__":
    test_chrome_connection()