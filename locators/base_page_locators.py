from selenium.webdriver.common.by import By

class BasePageLocators:
    """
    Локаторы элементов базовой страницы, используемые для навигации и проверки интерфейса
    """

    CONSTRUCTOR_BUTTON = (
        By.XPATH,
        "//a[@href='/' and .//p[text()='Конструктор']]"
    )  # Кнопка перехода к конструктору
    ORDER_FEED_BUTTON = (
        By.XPATH,
        "//a[@href='/feed' and .//p[text()='Лента Заказов']]"
    )  # Кнопка открытия ленты заказов
    LOGO = (
        By.XPATH,
        "//div[@class='AppHeader_header__logo__2D0X2']"
    )  # Логотип в хедере
    PERSONAL_ACCOUNT_BUTTON = (
        By.XPATH,
        "//a[@href='/account' and .//p[text()='Личный Кабинет']]"
    )  # Кнопка личного кабинета