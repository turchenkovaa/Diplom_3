from selenium.webdriver.common.by import By

class LoginPageLocators:
    """
    Локаторы элементов страницы входа в аккаунт
    """

    EMAIL = (By.XPATH, './/input[@type="text"]')             # Поле для ввода email или логина
    PASSWORD = (By.XPATH, './/input[@type="password"]')      # Поле для ввода пароля
    LOGIN_BUTTON = (By.XPATH, ".//button[text() = 'Войти']") # Кнопка входа