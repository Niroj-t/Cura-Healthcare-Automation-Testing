# import pytest
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from pages.home_page import HomePage
# from pages.login_page import LoginPage
# from pages.appointment_page import AppointmentPage
# from pages.confirmation_page import ConfirmationPage
# from utils.config import Config

# def test_valid_login(driver):
#     home = HomePage(driver)
#     home.go_to_login()  # click Make Appointment

#     login = LoginPage(driver)
#     login.login(Config.USERNAME, Config.PASSWORD)

#     # Wait until appointment page loads
#     appointment = AppointmentPage(driver)
#     wait = WebDriverWait(driver, 10)
#     assert appointment.is_visible(AppointmentPage.FACILITY), "Login failed: Appointment page not loaded"

#     # Book an appointment
#     appointment.book_appointment()

#     # Verify confirmation
#     confirmation = ConfirmationPage(driver)
#     wait.until(EC.visibility_of_element_located(ConfirmationPage.TITLE))
#     title_text = confirmation.get_title()
#     assert "Appointment Confirmation" in title_text
