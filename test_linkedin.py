from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.linkedin.com")

input("Log in manually and press Enter once you see the feed...")

driver.get(
    "https://www.linkedin.com/search/results/content/?keywords=Java%20Developer%20Contract"
)

time.sleep(10)

print("Current URL:", driver.current_url)
# Click all "... more" buttons
more_buttons = driver.find_elements(
    By.XPATH,
    "//button[contains(., 'more')]"
)

print("More buttons found:", len(more_buttons))

for button in more_buttons:
    try:
        driver.execute_script(
            "arguments[0].click();",
            button
        )
        time.sleep(1)
    except:
        pass
import re

all_text = driver.find_element(By.TAG_NAME, "body").text

print("\n===== PAGE CONTENT =====\n")
print(all_text[:5000])   # Print first 5000 characters

emails = re.findall(
    r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',
    all_text
)

print("\nEmails found:", emails)

posts = driver.find_elements(By.TAG_NAME, "span")

print("Number of elements found:", len(posts))

for i in range(min(20, len(posts))):
    text = posts[i].text.strip()
    if text:
        print(f"{i+1}. {text}")

input("Press Enter to close...")
driver.quit()