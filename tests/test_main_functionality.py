import allure
from pages.main_page import MainPage
from pages.feed_page import FeedPage

@allure.feature("Основной функционал")
class TestMainFunctionality:

    @allure.title("Переход в Конструктор")
    def test_switch_to_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.click_order_feed()
        main_page.click_constructor()
        actual_text = main_page.get_constructor_header_text()
        assert actual_text == "Соберите бургер"

    @allure.title("Переход в Ленту заказов")
    def test_switch_to_feed(self, driver):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        main_page.click_order_feed()
        actual_text = feed_page.get_feed_header_text()
        assert actual_text == "Лента заказов"

    @allure.title("Открытие модального окна ингредиента")
    def test_open_ingredient_modal(self, driver):
        main_page = MainPage(driver)
        main_page.click_ingredient()
        assert main_page.is_modal_visible()

    @allure.title("Закрытие модального окна ингредиента")
    def test_close_ingredient_modal(self, driver):
        main_page = MainPage(driver)
        main_page.click_ingredient()
        main_page.close_modal()
        main_page.wait_for_modal_to_disappear()
        assert not main_page.is_modal_visible()

    @allure.title("Увеличение счетчика ингредиента")
    def test_ingredient_counter_increase(self, driver):
        main_page = MainPage(driver)
        try:
            count_before = int(main_page.get_ingredient_counter())
        except:
            count_before = 0        
        main_page.add_ingredient_to_order()
        count_after = int(main_page.get_ingredient_counter())
        assert count_after == count_before + 2