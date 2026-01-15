import allure
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
from locators import FeedPageLocators

class FeedPage(BasePage):
    
    @allure.step("Получить количество выполненных заказов за все время")
    def get_total_orders_count(self):
        return int(self.get_text(FeedPageLocators.TOTAL_COUNT))

    @allure.step("Получить количество выполненных заказов за сегодня")
    def get_today_orders_count(self):
        return int(self.get_text(FeedPageLocators.TODAY_COUNT))
    
    @allure.step("Ждать увеличения счетчика заказов за все время")
    def get_total_count_after_increase(self, prev_count):
        def _has_increased(driver):
            try:
                text = self.get_text(FeedPageLocators.TOTAL_COUNT)
                current = int(text)
                return current if current > prev_count else False
            except ValueError:
                return False
        return WebDriverWait(self.driver, 5).until(_has_increased)

    @allure.step("Ждать увеличения счетчика заказов за сегодня")
    def get_today_count_after_increase(self, prev_count):
        def _has_increased(driver):
            try:
                text = self.get_text(FeedPageLocators.TODAY_COUNT)
                current = int(text)
                return current if current > prev_count else False
            except ValueError:
                return False
        return WebDriverWait(self.driver, 5).until(_has_increased)
        
    @allure.step("Проверить наличие номера заказа {order_id} в разделе 'В работе'")
    def is_order_in_progress(self, order_id):
        target_xpath = FeedPageLocators.ORDER_IN_WORK_TEMPLATE.format(order_id)
        from selenium.webdriver.common.by import By
        return self.is_element_visible((By.XPATH, target_xpath), time=10)
    
    @allure.step("Получить текст заголовка Ленты заказов")
    def get_feed_header_text(self):
        return self.get_text(FeedPageLocators.FEED_HEADER)