import pytest
from selenium import webdriver
from utils.config import Config

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    if Config.HEADLESS:
        options.add_argument("--headless")
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    driver.get(Config.BASE_URL)  # navigate to base URL
    yield driver
    driver.quit()
