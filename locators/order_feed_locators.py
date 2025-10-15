from selenium.webdriver.common.by import By

class OrderFeedLocators:
    """
    Локаторы элементов ленты заказов и статистики по заказам
    """

    # Общие счетчики заказов
    TOTAL_ORDERS_SECTION = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")  # Общее выполнено за всё время
    TODAY_ORDERS_SECTION = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")   # Выполнено за сегодня

    # Блок статистики заказов
    ORDERS_STATS = (By.XPATH, "//div[contains(@class, 'OrderFeed_orderStats__')]") 

    # Лента заказов
    ORDERS_LIST = (By.XPATH, "//div[contains(@class, 'OrderFeed_orderList__')]")  # Список заказов
    ORDER_CARD = (By.XPATH, "//li[contains(@class, 'OrderHistory_orderItem__')]")  # Карточка отдельного заказа
    ORDER_NUMBER = (By.XPATH, ".//p[contains(@class, 'OrderHistory_textBox__')]") # Номер заказа внутри карточки

    # Заказы в процессе
    IN_PROGRESS_SECTION = (By.XPATH, ".//ul[contains(@class, 'OrderFeed_orderListReady__')]") # Секция заказов в работе
    IN_PROGRESS_ORDER = (By.XPATH, ".//li[contains(@class, 'text text_type_')]")          # Отдельный заказ в процессе

    # Общие показатели количества заказов
    TOTAL_ORDERS_COUNT = (By.XPATH, "(//p[contains(@class, 'OrderFeed_number__')])[1]")  # Общее число заказов
    TODAY_ORDERS_COUNT = (By.XPATH, "(//p[contains(@class, 'OrderFeed_number__')])[2]")   # Заказы за сегодня