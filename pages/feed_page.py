import allure
import time
from pages.base_page import BasePage
from locators import FeedPageLocators

class FeedPage(BasePage):
    
    @allure.step("Получить количество выполненных заказов за все время")
    def get_total_orders_count(self):
        return int(self.get_text(FeedPageLocators.TOTAL_COUNT))

    @allure.step("Получить количество выполненных заказов за сегодня")
    def get_today_orders_count(self):
        return int(self.get_text(FeedPageLocators.TODAY_COUNT))
        
    @allure.step("Проверить наличие номера заказа в разделе 'В работе'")
    def is_order_in_progress(self, order_id):
        attempts = 5
        print(f"\nИщем заказ с номером: '{order_id}'")
        while attempts > 0:
            try:
                orders_elements = self.driver.find_elements(*FeedPageLocators.IN_PROGRESS_LIST)
                visible_orders = [el.text.strip() for el in orders_elements]
                print(f"Попытка {6-attempts}: Вижу заказы: {visible_orders}")
                for text in visible_orders:
                    if order_id in text:
                        return True
            except Exception as e:
                print(f"Ошибка: {e}")
            time.sleep(2)
            attempts -= 1
        return False