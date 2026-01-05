from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

class PurchasePage:
    def __init__(self, driver):
        self.driver = driver
        self.input_name = (By.ID, "inputName")
        self.address = (By.ID, "address")
        self.city = (By.ID, "city")
        self.state = (By.ID, "state")
        self.zip_code = (By.ID, "zipCode")
        self.card_type = (By.ID, "cardType")
        self.credit_card_number = (By.ID, "creditCardNumber")
        self.name_on_card = (By.ID, "nameOnCard")
        self.submit_button = (By.CSS_SELECTOR, "input[type='submit']")

    def fill_passenger_details(self, name, address, city, state, zip_code):
        self.driver.find_element(*self.input_name).send_keys(name)
        self.driver.find_element(*self.address).send_keys(address)
        self.driver.find_element(*self.city).send_keys(city)
        self.driver.find_element(*self.state).send_keys(state)
        self.driver.find_element(*self.zip_code).send_keys(zip_code)

    def fill_credit_card_details(self, card_type, card_number, name_on_card):
        card_type_select = Select(self.driver.find_element(*self.card_type))
        card_type_select.select_by_value(card_type)
        self.driver.find_element(*self.credit_card_number).send_keys(card_number)
        self.driver.find_element(*self.name_on_card).send_keys(name_on_card)

    def click_purchase(self):
        self.driver.find_element(*self.submit_button).click()
