import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.appointment_page import AppointmentPage
from pages.confirmation_page import ConfirmationPage
from utils.config import Config

def test_book_appointment(driver):
    """
    Test flow:
    1. Navigate to login page
    2. Login with valid credentials
    3. Book an appointment
    4. Verify confirmation page
    """

    print("Step 1: Login to the application")
    home = HomePage(driver)
    home.go_to_login()
    print("Login page opened")
    time.sleep(3)

    print("Step 2: Enter credentials and login")
    login = LoginPage(driver)
    login.login(Config.USERNAME, Config.PASSWORD)
    print("Login successful")
    time.sleep(3)

    print("Step 3: Book an appointment")
    appointment = AppointmentPage(driver)
    if appointment.is_visible(AppointmentPage.FACILITY):
        print("Appointment page loaded")
    appointment.book_appointment()
    print("Appointment booked successfully")
    time.sleep(3)

    print("Step 4: Verify confirmation page")
    confirmation = ConfirmationPage(driver)
    wait = WebDriverWait(driver, 10)
    wait.until(EC.visibility_of_element_located(ConfirmationPage.TITLE))
    title = confirmation.get_title()
    print("Confirmation page title:", title)

    assert "Appointment Confirmation" in title
    print("Appointment confirmation verified successfully")
