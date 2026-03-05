from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

base_url = "https://script.google.com/a/macros/nal.vn/s/AKfycbxy2rabfeGP_xQD6dwD9Dck5hVVamHUzRM0igVQA4s6eXY3YCVZY9omWJwprNUQiZRf/exec?id="
qr = "QR-006-"

chrome_user_data_dir = "/Users/minhnt/Library/Application Support/Google/Chrome/"
profile_name = "Default" 

options = Options()
options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

# options.add_argument("--verbose") 

# options.add_argument(f"--user-data-dir={chrome_user_data_dir}")
# options.add_argument(f"--profile-directory={profile_name}")

driver = webdriver.Chrome(options=options)
driver.implicitly_wait(10)
# driver.get("https://www.google.com")

def fnc(code):
    qr_code = f"{qr}{code:04d}"
    driver.get(base_url + qr_code)
    # driver.get("https://google.com")
    # page_source = driver.page_source
    # print(page_source)
    # time.sleep(20)
    iframe = driver.find_element(By.ID, "sandboxFrame")
    driver.switch_to.frame(iframe)
    child_iframe = driver.find_element(By.ID, "userHtmlFrame")
    driver.switch_to.frame(child_iframe)

    # page_source = driver.page_source
    # print(page_source)

    button_selector = "submitBtn"

    # button = driver.find_element(By.ID, button_selector)
    # button.click()
    # driver.switch_to.default_content()
    # page_source = driver.page_source
    # print(page_source)
    try:
        element = WebDriverWait(driver, 20).until(
                EC.presence_of_element_located((By.ID, button_selector))
            )
        element.click()
        print(f"{qr_code}: OK")
    except:
        print(f"{qr_code}: NG")

for i in range(1, 20):
    fnc(i)