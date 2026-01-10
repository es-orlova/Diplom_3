import pytest
from selenium import webdriver
from data import Urls, UserData
from pages.login_page import LoginPage

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options)
    driver.get(Urls.BASE_URL)
    yield driver
    driver.quit()

@pytest.fixture
def login(driver):
    login_page = LoginPage(driver)
    login_page.login(UserData.EMAIL, UserData.PASSWORD)
