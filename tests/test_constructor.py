import allure
from config.urls import Urls
from pages.home_page import HomePage

@allure.feature('Конструктор бургеров')
class TestConstructor:
    
    @allure.title('Открыть раздел "Конструктор"')
    def test_navigate_to_constructor(self, setup_driver):
        # Создаем объект главной страницы
        home_page = HomePage(setup_driver)
        
        home_page.click_constructor()
        
        # Получаем текущий URL без последнего символа
        current_url = home_page.get_current_url()[:-1]
        
        # Проверяем, что мы на нужной странице
        assert current_url == Urls.BASE_URL, \
            "Не удалось открыть раздел Конструктор"
    
    @allure.title('Открыть раздел "Лента Заказов"')
    def test_navigate_to_order_feed(self, setup_driver):
        # Создаем объект главной страницы
        home_page = HomePage(setup_driver)
        
        home_page.click_order_feed()
        
        current_url = home_page.get_current_url()
        
        # Проверяем, что URL соответствует разделу ленты заказов
        assert current_url == Urls.ORDER_FEED_URL, \
            "Не удалось открыть раздел Лента Заказов"