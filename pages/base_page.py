import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Найти элемент с ожиданием: {locator}")
    def find_element(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(EC.presence_of_element_located(locator))
    
    @allure.step("Найти все элементы: {locator}")
    def find_elements(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(EC.presence_of_all_elements_located(locator))

    @allure.step("Кликнуть по элементу: {locator}")
    def click_element(self, locator, time=10):
        element = WebDriverWait(self.driver, time).until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step("JS Клик по элементу: {locator}")
    def click_using_js(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Получить текст элемента: {locator}")
    def get_text(self, locator, time=10):
        element = WebDriverWait(self.driver, time).until(EC.visibility_of_element_located(locator))
        return element.text

    @allure.step("Проверить видимость элемента: {locator}")
    def is_element_visible(self, locator, time=5):
        try:
            WebDriverWait(self.driver, time).until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False

    @allure.step("Ждать исчезновения элемента: {locator}")
    def wait_for_invisibility(self, locator, time=10):
        WebDriverWait(self.driver, time).until(EC.invisibility_of_element_located(locator))
            
    @allure.step("Перетащить элемент {source_locator} в {target_locator}")
    def drag_and_drop(self, source_locator, target_locator):
        source = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(source_locator))
        target = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(target_locator))
        action = ActionChains(self.driver)
        action.drag_and_drop(source, target).perform()

    @allure.step("Получить текст элемента {locator}, отличный от '{unexpected_text}'")
    def get_text_excluding(self, locator, unexpected_text, time=15):
        def _check_text(driver):
            try:
                element = driver.find_element(*locator)
                text = element.text.strip()
                if text and text != unexpected_text:
                    return text
                return False
            except:
                return False
        return WebDriverWait(self.driver, time).until(_check_text)

    @allure.step("Ввести текст '{text}' в поле {locator}")
    def set_text(self, locator, text, time=10):
        element = WebDriverWait(self.driver, time).until(EC.visibility_of_element_located(locator))
        element.click()
        element.clear()
        element.send_keys(text) 