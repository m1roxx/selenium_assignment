from selenium.webdriver.common.by import By

class FlightsPage:
    def __init__(self, driver):
        self.driver = driver
        self.flight_rows = (By.CSS_SELECTOR, "tbody tr")
        self.choose_flight_buttons = (By.CSS_SELECTOR, "input[value='Choose This Flight']")

    def get_flight_count(self):
        flight_rows = self.driver.find_elements(*self.flight_rows)
        return len(flight_rows)

    def select_first_flight(self):
        choose_buttons = self.driver.find_elements(*self.choose_flight_buttons)
        if choose_buttons:
            choose_buttons[0].click()
        else:
            raise Exception("No flight selection buttons found")

    def has_flights_available(self):
        return self.get_flight_count() > 0
