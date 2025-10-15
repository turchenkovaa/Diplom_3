import allure
from pages.base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators

class OrderFeedPage(BasePage):
    """
    Страница ленты заказов. Методы для получения информации о заказах и их статусах
    """

    @allure.step('Получить общее количество завершенных заказов')
    def get_total_orders_count(self):

        elements = self.find_element(OrderFeedLocators.TOTAL_ORDERS_COUNT)
        # Берём текст первого элемента и преобразуем в int
        return int(elements[0].text) if elements else 0

    @allure.step('Получить количество заказов, выполненных за текущий день')
    def get_today_orders_count(self):

        elements = self.find_element(OrderFeedLocators.TODAY_ORDERS_COUNT)
        # Берём текст второго элемента, если он есть, и преобразуем в int
        return int(elements[1].text) if len(elements) > 1 else 0

    @allure.step('Получить список номеров заказов, находящихся в работе')
    def get_orders_in_progress(self):

        orders = []
        # Дожидаемся загрузки секции "В работе"
        progress_section = self.wait_for_element(OrderFeedLocators.IN_PROGRESS_SECTION)
        order_elements = progress_section.find_elements(*OrderFeedLocators.IN_PROGRESS_ORDER)
        
        # Извлекаем текст каждого заказа и добавляем в список
        for order_element in order_elements:
            orders.append(order_element.text)
        
        return orders

    @allure.step('Проверить, присутствует ли заказ с номером {order_number} в разделе "В работе"')
    def is_order_in_progress(self, order_number):

        orders_in_progress = self.get_orders_in_progress()
        # Проверяем, содержится ли номер заказа в любом из элементов списка
        return any(str(order_number) in order for order in orders_in_progress)