import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# TEST CASE 1: Username Benar dan Password Benar
def run_scenario_1():
    print("\n--- Running Scenario 1: Username Benar dan Password Benar ---")
    # Buka browser baru untuk Tes 1
    driver = webdriver.Chrome()
    
    try:
        # Given the user is on the login page "https://the-internet.herokuapp.com/login"
        driver.get("https://the-internet.herokuapp.com/login")

        # When the user enters username "tomsmith"
        driver.find_element(By.ID, "username").send_keys("tomsmith")

        # And the user enters password "SuperSecretPassword!"
        driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")

        # And the user clicks on the login button
        driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()

        # Then the user should be redirected to the secure area page
        WebDriverWait(driver, 5).until(EC.url_contains("/secure"))

        # And a success message "You logged into a secure area!" should be displayed
        success_message = driver.find_element(By.ID, "flash").text
        if "You logged into a secure area!" in success_message:
            print("=> Scenario 1: PASSED (Sukses Login)")
            
    except Exception as e:
        print(f"=> Scenario 1: FAILED dengan error: {e}")
    finally:
        # Quit browser pertama setelah Tes 1 selesai
        time.sleep(2)
        driver.quit()



# TEST CASE 2: Username Benar dan Password Salah

def run_scenario_2():
    print("\n--- Running Scenario 2: Username Benar dan Password Salah ---")
    # Buka browser baru lagi untuk Tes 2
    driver = webdriver.Chrome()
    
    try:
        # Given the user is on the login page
        driver.get("https://the-internet.herokuapp.com/login")

        # When the user enters username "tomsmith"
        driver.find_element(By.ID, "username").send_keys("tomsmith")

        # And the user enters password "WrongPassword123"
        driver.find_element(By.ID, "password").send_keys("WrongPassword123")

        # And the user clicks on the login button
        driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()

        # Then the user should see an error message "Your username is invalid!"
        flash_element = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.ID, "flash"))
        )
        error_message = flash_element.text
        
        if "invalid" in error_message.lower():
            print("=> Scenario 2: PASSED (Gagal Login Sesuai Ekspektasi)")
        else:
            print(f"=> Scenario 2: FAILED (Teks tidak sesuai: {error_message})")
            
    except Exception as e:
        print(f"=> Scenario 2: FAILED dengan error: {e}")
    finally:
        # Quit browser kedua setelah Tes 2 selesai
        time.sleep(2)
        driver.quit()



if __name__ == "__main__":
    run_scenario_1()
    time.sleep(1) 
    run_scenario_2()
    
    print("\n--- Semua Test Selesai Dijalankan! ---")