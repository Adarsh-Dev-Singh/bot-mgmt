from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.action_chains import ActionChains
import time

# Path to your ChromeDriver
CHROMEDRIVER_PATH = "chromedriver.exe"  # Change this if needed

# Flipkart login credentials
USERNAME = "jamwalansh987@gmail.com"
PASSWORD = "your-password"
PRODUCT_URL = "https://www.flipkart.com/vebnor-printed-men-polo-neck-dark-green-t-shirt/p/itmd131368759687?pid=TSHGQAJ4KYG4HQZ5&lid=LSTTSHGQAJ4KYG4HQZ5R6PLUF&marketplace=FLIPKART&store=clo%2Fash&srno=b_1_1&otracker=browse&fm=organic&iid=en_Aqi3GAYqzmC8s-vuCRmDrX0O8GXHFKFIYL-8PQvlz0sMuxRAV1Iapwc7m7JwYiaAQ-5GHCnrvZhtyfa4A3v5lw%3D%3D&ppt=browse&ppn=browse&ssid=g1yvvksm8g0000001742218214096"  # Change to actual product link

# Set up Selenium WebDriver
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)
service = Service(CHROMEDRIVER_PATH)
driver = webdriver.Chrome(service=service, options=options)

try:
    # Open Flipkart
    driver.get("https://www.flipkart.com/")
    time.sleep(3)

    # Close login popup if it appears
    try:
        close_button = driver.find_element(By.XPATH, "//button[contains(text(),'✕')]")
        close_button.click()
        time.sleep(2)
    except:
        pass

    # Click on Login
    driver.get("https://www.flipkart.com/account/login")
    time.sleep(3)

    # Enter Username
    email_input = driver.find_element(By.XPATH, "//input[@class='_2IX_2- VJZDxU']")
    email_input.send_keys(USERNAME)
    time.sleep(1)

    # Enter Password
    password_input = driver.find_element(By.XPATH, "//input[@type='password']")
    password_input.send_keys(PASSWORD)
    time.sleep(1)

    # Click Login Button
    login_button = driver.find_element(By.XPATH, "//button[contains(text(),'Login')]")
    login_button.click()
    time.sleep(5)

    # Navigate to product page
    driver.get(PRODUCT_URL)
    time.sleep(3)

    # Click on "Add to Cart"
    try:
        add_to_cart = driver.find_element(By.XPATH, "//button[contains(text(),'Add to Cart')]")
        add_to_cart.click()
        time.sleep(3)
    except:
        print("Product might be out of stock.")

    # Proceed to Checkout
    driver.get("https://www.flipkart.com/viewcart")
    time.sleep(3)

    # Click "Place Order"
    try:
        place_order = driver.find_element(By.XPATH, "//button[contains(text(),'Place Order')]")
        place_order.click()
        time.sleep(3)
    except:
        print("Couldn't proceed to checkout.")

    print("Automation completed!")

except Exception as e:
    print(f"Error: {e}")

finally:
    driver.quit()
