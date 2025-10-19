import allure
from pages.home_page import HomePage

@allure.feature('Работа с ингредиентами')
class TestIngredients:

    @allure.title('Открытие модального окна с подробной информацией об ингредиенте')
    def test_ingredient_modal_opening(self, setup_driver):
        home_page = HomePage(setup_driver)

        # Нажимаем на ингредиент, чтобы открыть подробности
        home_page.click_ingredient()

        # Проверяем, что модальное окно отображается
        assert home_page.is_modal_visible(), "Модальное окно не открылось"


    @allure.title('Закрытие модального окна с информацией об ингредиенте')
    def test_ingredient_modal_closing(self, setup_driver):
        home_page = HomePage(setup_driver)

        # Открываем и закрываем модальное окно
        home_page.click_ingredient()
        home_page.close_modal()

        # Проверяем, что окно скрыто
        assert home_page.is_modal_invisible(), "Модальное окно не закрылось"


    @allure.title('Повышение счетчика ингредиента после добавления')
    def test_ingredient_counter_increase(self, setup_driver):
        home_page = HomePage(setup_driver)

        initial_counter = home_page.get_ingredient_counter()
        home_page.add_bun()
        new_counter = home_page.get_ingredient_counter()

        # Проверка, что счетчик увеличился
        assert new_counter > initial_counter, "Счетчик ингредиента не увеличился"