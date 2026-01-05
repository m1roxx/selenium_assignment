from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.departure_select = (By.NAME, "fromPort")
        self.destination_select = (By.NAME, "toPort")
        self.submit_button = (By.CSS_SELECTOR, "input[type='submit']")

    def select_departure_city(self, city):
        departure_select = Select(self.driver.find_element(*self.departure_select))
        departure_select.select_by_value(city)

    def select_destination_city(self, city):
        destination_select = Select(self.driver.find_element(*self.destination_select))
        destination_select.select_by_value(city)

    def click_find_flights(self):
        self.driver.find_element(*self.submit_button).click()
