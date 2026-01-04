import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options)
    driver.get("https://stellarburgers.education-services.ru/")
    yield driver
    driver.quit()

@pytest.fixture
def login(driver):
    driver.find_element("xpath", "//button[text()='Войти в аккаунт']").click()
    driver.find_element("xpath", "//input[@name='name']").send_keys("elena_1@mail.ru")
    driver.find_element("xpath", "//input[@name='Пароль']").send_keys("password")
    driver.find_element("xpath", "//button[text()='Войти']").click()
    from selenium.webdriver.support.wait import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    WebDriverWait(driver, 10).until(EC.url_to_be("https://stellarburgers.education-services.ru/"))
