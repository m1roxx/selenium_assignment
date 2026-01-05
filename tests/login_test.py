from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from driver_setup import get_driver

def test_login_logout_functionality():
    driver = get_driver()
    wait = WebDriverWait(driver, 10)

    driver.get("https://practicetestautomation.com/practice-test-login/")

    username_field = driver.find_element(By.ID, "username")
    password_field = driver.find_element(By.ID, "password")
    submit_button = driver.find_element(By.ID, "submit")

    username_field.clear()
    username_field.send_keys("student")
    password_field.clear()
    password_field.send_keys("Password123")

    submit_button.click()

    wait.until(EC.url_contains("logged-in-successfully"))

    success_heading = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "h1"))
    )
    assert "Logged In Successfully" in success_heading.text

    success_text = driver.find_element(By.CSS_SELECTOR, "strong")
    assert "Congratulations student. You successfully logged in!" in success_text.text

    logout_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//a[text()='Log out']"))
    )
    assert logout_button.is_displayed()

    logout_button.click()

    wait.until(EC.url_contains("practice-test-login"))

    login_heading = driver.find_element(By.CSS_SELECTOR, "h2")
    assert "Test login" in login_heading.text

    print("✓ Test 1 passed: Positive login and logout functionality")

    username_field = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "input#username"))
    )
    password_field = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "input#password"))
    )

    username_field.clear()
    username_field.send_keys("incorrectUser")
    password_field.clear()
    password_field.send_keys("Password123")

    submit_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[@id='submit']"))
    )
    submit_button.click()

    error_message = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "div.show"))
    )
    assert "Your username is invalid!" in error_message.text

    print("✓ Test 2 passed: Negative username test")

    username_field = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "input[name='username']"))
    )
    password_field = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "input[name='password']"))
    )

    username_field.clear()
    username_field.send_keys("student")
    password_field.clear()
    password_field.send_keys("incorrectPassword")

    submit_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[@id='submit']"))
    )
    submit_button.click()

    error_message = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "div.show"))
    )
    assert "Your password is invalid!" in error_message.text

    print("✓ Test 3 passed: Negative password test")

    driver.quit()

if __name__ == "__main__":
    test_login_logout_functionality()
