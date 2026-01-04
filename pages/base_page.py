from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def find_element(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(EC.presence_of_element_located(locator))

    def click_element(self, locator, time=10):
        element = WebDriverWait(self.driver, time).until(EC.element_to_be_clickable(locator))
        element.click()
        
    def click_using_js(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)

    def get_text(self, locator, time=10):
        element = WebDriverWait(self.driver, time).until(EC.visibility_of_element_located(locator))
        return element.text

    def is_element_visible(self, locator, time=5):
        try:
            WebDriverWait(self.driver, time).until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False
            
    def drag_and_drop(self, source_locator, target_locator):
        source = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(source_locator))
        target = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(target_locator))
        from selenium.webdriver import ActionChains
        action = ActionChains(self.driver)
        action.drag_and_drop(source, target).perform()

    def wait_for_invisibility(self, locator, time=10):
        WebDriverWait(self.driver, time).until(EC.invisibility_of_element_located(locator))