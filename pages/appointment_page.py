from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage
from utils.config import Config

class AppointmentPage(BasePage):
    FACILITY = (By.ID, "combo_facility")
    READMISSION = (By.ID, "chk_hospotal_readmission")
    PROGRAM = (By.ID, "radio_program_medicare")
    VISIT_DATE = (By.ID, "txt_visit_date")
    COMMENT = (By.ID, "txt_comment")
    BOOK_BTN = (By.ID, "btn-book-appointment")

    def book_appointment(self):
        # Select facility
        Select(self.driver.find_element(*self.FACILITY)).select_by_visible_text(Config.FACILITY)
        self.click(self.READMISSION)
        self.click(self.PROGRAM)
        self.type(self.VISIT_DATE, Config.VISIT_DATE)
        self.type(self.COMMENT, Config.COMMENT)
        self.click(self.BOOK_BTN)
