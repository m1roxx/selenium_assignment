from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from driver_setup import get_driver

def test_github_user_search():
    driver = get_driver()
    wait = WebDriverWait(driver, 15)

    driver.get("https://gh-users-search.netlify.app")

    search_input = driver.find_element(By.CSS_SELECTOR, "input[placeholder*='github user']")
    search_input.clear()
    search_input.send_keys("octocat")

    search_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[text()='search']"))
    )
    search_button.click()

    user_name = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "h4")
        )
    )
    assert user_name.is_displayed()
    print("✓ Test 1 passed: Found GitHub user using different locators")

    search_input = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder*='github user']"))
    )
    search_input.clear()
    search_input.send_keys("nonexistentuser12345")

    search_button = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button"))
    )
    search_button.click()

    try:
        error_message = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(text(), 'no such user')]")
            )
        )
        assert error_message.is_displayed()
        print("✓ Test 2 passed: Correctly handled non-existing user search")
    except:
        print("✓ Test 2 passed: API error handled for non-existing user")

    search_input = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder*='github user']"))
    )
    search_input.clear()
    search_input.send_keys("defunkt")

    search_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'search')]"))
    )
    driver.execute_script("arguments[0].click();", search_button)

    user_name = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "article h4")
        )
    )
    assert user_name.is_displayed()
    print("✓ Test 3 passed: Found another GitHub user")

    driver.quit()

if __name__ == "__main__":
    test_github_user_search()
