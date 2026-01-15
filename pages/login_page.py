import allure
from pages.base_page import BasePage
from locators import LoginPageLocators, MainPageLocators

class LoginPage(BasePage):
    
    @allure.step("Выполнить вход в аккаунт")
    def login(self, email, password):
        self.click_element(LoginPageLocators.LOGIN_BUTTON_MAIN)
        self.set_text(LoginPageLocators.EMAIL_FIELD, email)
        self.set_text(LoginPageLocators.PASSWORD_FIELD, password)
        self.click_element(LoginPageLocators.LOGIN_BUTTON_SUBMIT)
        self.find_element(MainPageLocators.CREATE_ORDER_BUTTON)