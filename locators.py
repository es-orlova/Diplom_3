from selenium.webdriver.common.by import By

class BasePageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, "//a[@href='/']")
    ORDER_FEED_BUTTON = (By.XPATH, "//a[@href='/feed']")
    ACCOUNT_PROFILE_BUTTON = (By.XPATH, "//a[@href='/account']")

class MainPageLocators:
    BUN_INGREDIENT = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient_ingredient')])[1]")
    INGREDIENT_COUNTER = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient_ingredient')])[1]//p[contains(@class, 'counter__num')]")
    
    MODAL_WINDOW = (By.XPATH, "//div[contains(@class, 'Modal_modal__content')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
    
    BASKET_AREA = (By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]")
    CREATE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    
    ORDER_ID_IN_MODAL = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title')]")
    CLOSE_ORDER_MODAL = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
    CONSTRUCTOR_HEADER = (By.XPATH, "//h1[text()='Соберите бургер']")

class FeedPageLocators:
    TOTAL_COUNT = (By.XPATH, "//p[contains(text(),'Выполнено за все время')]/following-sibling::p[contains(@class, 'digits')]")
    TODAY_COUNT = (By.XPATH, "//p[contains(text(),'Выполнено за сегодня')]/following-sibling::p[contains(@class, 'digits')]")
    ORDER_IN_WORK_TEMPLATE = "//p[contains(@class, 'text_type_digits-default')][contains(text(), '{}')]"
    FEED_HEADER = (By.XPATH, "//h1[text()='Лента заказов']")

class LoginPageLocators:
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")
    EMAIL_FIELD = (By.XPATH, "//input[@name='name']")
    PASSWORD_FIELD = (By.XPATH, "//input[@name='Пароль']")
    LOGIN_BUTTON_SUBMIT = (By.XPATH, "//button[text()='Войти']")