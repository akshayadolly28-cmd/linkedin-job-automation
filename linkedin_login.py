from selenium import webdriver
import time

driver = webdriver.Chrome()

print("Opening LinkedIn Login...")
driver.get("https://www.linkedin.com/login")

input("After logging into LinkedIn manually, come back here and press Enter...")

print("Opening search page...")

print("Current URL:", driver.current_url)

input("Press Enter to continue...")
time.sleep(20)

input("Press Enter to close...")

driver.quit()