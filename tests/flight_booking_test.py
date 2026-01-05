import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from driver_setup import get_driver
from pages.home_page import HomePage
from pages.flights_page import FlightsPage
from pages.purchase_page import PurchasePage
from pages.confirmation_page import ConfirmationPage

def test_complete_flight_booking():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler()
        ]
    )
    logger = logging.getLogger(__name__)

    logger.info("🚀 Starting complete flight booking test")

    driver = get_driver()
    wait = WebDriverWait(driver, 10)

    logger.info("🌐 Navigating to BlazeDemo home page")
    driver.get("https://blazedemo.com")
    assert "BlazeDemo" in driver.title
    logger.info("✅ Home page loaded successfully")

    logger.info("✈️ Selecting flight route: Paris → London")
    home_page = HomePage(driver)
    home_page.select_departure_city("Paris")
    home_page.select_destination_city("London")
    logger.info("🔍 Clicking 'Find Flights' button")
    home_page.click_find_flights()

    logger.info("⏳ Waiting for flights page to load")
    wait.until(EC.title_contains("reserve"))
    assert "BlazeDemo - reserve" == driver.title
    logger.info("✅ Flights selection page loaded")

    logger.info("📋 Checking flight availability")
    flights_page = FlightsPage(driver)
    assert flights_page.has_flights_available()
    logger.info("🎯 Selecting first available flight")
    flights_page.select_first_flight()

    logger.info("⏳ Waiting for purchase page to load")
    wait.until(EC.title_contains("Purchase"))
    assert "BlazeDemo Purchase" == driver.title
    logger.info("✅ Purchase page loaded")

    logger.info("📝 Filling passenger details")
    purchase_page = PurchasePage(driver)
    purchase_page.fill_passenger_details(
        name="John Doe",
        address="123 Main St",
        city="Anytown",
        state="CA",
        zip_code="12345"
    )
    logger.info("💳 Filling credit card details")
    purchase_page.fill_credit_card_details(
        card_type="visa",
        card_number="1234567890123456",
        name_on_card="John Doe"
    )
    logger.info("🛒 Clicking 'Purchase Flight' button")
    purchase_page.click_purchase()

    logger.info("⏳ Waiting for confirmation page")
    wait.until(EC.title_contains("Confirmation"))
    assert "BlazeDemo Confirmation" == driver.title
    logger.info("✅ Confirmation page loaded")

    logger.info("🔍 Verifying successful booking message")
    confirmation_page = ConfirmationPage(driver)
    assert confirmation_page.is_booking_successful()
    logger.info("🎉 Booking completed successfully!")

    logger.info("✅ Test passed: Complete flight booking with title checkpoints")

    driver.quit()
    logger.info("🔚 Test completed, browser closed")

if __name__ == "__main__":
    test_complete_flight_booking()
