import allure
from pages.base_page import BasePage
from locators import MainPageLocators, BasePageLocators

class MainPage(BasePage):
    
    @allure.step("Открыть конструктор")
    def click_constructor(self):
        self.click_using_js(BasePageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Открыть ленту заказов")
    def click_order_feed(self):
        self.click_using_js(BasePageLocators.ORDER_FEED_BUTTON)

    @allure.step("Кликнуть на ингредиент")
    def click_ingredient(self):
        self.click_element(MainPageLocators.BUN_INGREDIENT)

    @allure.step("Закрыть модальное окно")
    def close_modal(self):
        self.click_using_js(MainPageLocators.MODAL_CLOSE_BUTTON)

    @allure.step("Проверить видимость модального окна")
    def is_modal_visible(self):
        return self.is_element_visible(MainPageLocators.MODAL_WINDOW)

    @allure.step("Добавить ингредиент в заказ")
    def add_ingredient_to_order(self):
        self.drag_and_drop(MainPageLocators.BUN_INGREDIENT, MainPageLocators.BASKET_AREA)

    @allure.step("Получить значение счетчика ингредиента")
    def get_ingredient_counter(self):
        return self.get_text(MainPageLocators.INGREDIENT_COUNTER)

    @allure.step("Оформить заказ и получить его номер")
    def place_order(self):
        self.click_element(MainPageLocators.CREATE_ORDER_BUTTON)
        self.find_element(MainPageLocators.MODAL_WINDOW)
        import time
        order_id = "9999"
        attempts = 10 
        
        while attempts > 0:
            try:
                text = self.find_element(MainPageLocators.ORDER_ID_IN_MODAL).text.strip()
                if text and text != "9999" and text != "":
                    order_id = text
                    break
            except:
                pass
            time.sleep(0.5)
            attempts -= 1
        self.click_using_js(MainPageLocators.CLOSE_ORDER_MODAL)
        return order_id
    
    @allure.step("Ждать исчезновения модального окна")
    def wait_for_modal_to_disappear(self):
        self.wait_for_invisibility(MainPageLocators.MODAL_WINDOW)