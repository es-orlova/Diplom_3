import allure
import time
from pages.main_page import MainPage
from pages.feed_page import FeedPage

@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title("Увеличение счетчика 'Выполнено за всё время' при создании заказа")
    def test_total_orders_counter(self, driver, login):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        main_page.click_order_feed()
        count_before = feed_page.get_total_orders_count()
        main_page.click_constructor()
        main_page.add_ingredient_to_order()
        main_page.place_order()
        main_page.click_order_feed()
        timeout = 5
        count_after = count_before
        while timeout > 0:
            current_count = feed_page.get_total_orders_count()
            if current_count > count_before:
                count_after = current_count
                break
            time.sleep(1)
            timeout -= 1
        assert count_after > count_before

    @allure.title("Увеличение счетчика 'Выполнено за сегодня' при создании заказа")
    def test_today_orders_counter(self, driver, login):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        main_page.click_order_feed()
        count_before = feed_page.get_today_orders_count()
        main_page.click_constructor()
        main_page.add_ingredient_to_order()
        main_page.place_order()
        main_page.click_order_feed()
        timeout = 5
        count_after = count_before
        while timeout > 0:
            current_count = feed_page.get_today_orders_count()
            if current_count > count_before:
                count_after = current_count
                break
            time.sleep(1)
            timeout -= 1
        assert count_after > count_before

    @allure.title("Номер заказа появляется в разделе 'В работе'")
    def test_order_appears_in_feed(self, driver, login):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        main_page.add_ingredient_to_order()
        order_id = main_page.place_order()
        main_page.click_order_feed()
        assert feed_page.is_order_in_progress(order_id)