import allure
from pages.base_page import BasePage
from locators import LoginPageLocators, MainPageLocators

class LoginPage(BasePage):
    
    @allure.step("Выполнить вход в аккаунт")
    def login(self, email, password):
        self.click_element(LoginPageLocators.LOGIN_BUTTON_MAIN)
        self.find_element(LoginPageLocators.EMAIL_FIELD).send_keys(email)
        self.find_element(LoginPageLocators.PASSWORD_FIELD).send_keys(password)
        self.click_element(LoginPageLocators.LOGIN_BUTTON_SUBMIT)
        self.find_element(MainPageLocators.CREATE_ORDER_BUTTON)