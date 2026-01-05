from selenium.webdriver.common.by import By

class ConfirmationPage:
    def __init__(self, driver):
        self.driver = driver
        self.success_message = (By.TAG_NAME, "h1")

    def get_success_message(self):
        return self.driver.find_element(*self.success_message).text

    def is_booking_successful(self):
        message = self.get_success_message()
        return "Thank you for your purchase today!" in message
