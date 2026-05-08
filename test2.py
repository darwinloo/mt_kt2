from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

try:
    driver.get("https://github.com/login")
    driver.maximize_window()

    username_input = wait.until(EC.presence_of_element_located((By.ID, "login_field")))
    username_input.send_keys("darwinloo")
    
    password_input = driver.find_element(By.ID, "password")
    password_input.send_keys("**********")

    submit_button = driver.find_element(By.NAME, "commit")
    submit_button.click()

    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[aria-label='Dashboard']")))
    print("Авторизация успешна!")
    
except Exception as e:
    print(f"Ошибка: {e}")
    
finally:
    driver.quit()