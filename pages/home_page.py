import allure
from pages.base_page import BasePage
from locators.home_page_locators import HomePageLocators
from locators.base_page_locators import BasePageLocators
from selenium.webdriver.common.by import By
from locators.ingredient_modal_locators import IngredientModalLocators


class HomePage(BasePage):
    @allure.step('Выбрать раздел "Конструктор"')
    def click_constructor(self):
        self.click_element(BasePageLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Выбрать раздел "Лента Заказов"')
    def click_order_feed(self):
        self.click_element(BasePageLocators.ORDER_FEED_BUTTON)

    @allure.step('Выбрать ингредиент по индексу {ingredient_index}')
    def click_ingredient(self, ingredient_index=0):
        ingredients = self.find_elements(HomePageLocators.INGREDIENT_ITEM)
        if ingredients and len(ingredients) > ingredient_index:
            ingredients[ingredient_index].click()
        else:
            raise Exception(f"Ингредиент с индексом {ingredient_index} не найден.")

    @allure.step('Закрытие модального окна')
    def close_modal(self):
        self.click_element(HomePageLocators.MODAL_CLOSE)

    @allure.step('Выбрать булочку для заказа')
    def add_bun(self):
        ingredient = self.wait_for_element(HomePageLocators.INGREDIENT_BUN)
        constructor = self.wait_for_element(HomePageLocators.BURGER_CONSTRUCTOR)
        self.drag_and_drop_element(ingredient, constructor)

    @allure.step('Выбрать соус для заказа')
    def add_sauce(self):
        ingredient = self.wait_for_element(HomePageLocators.INGREDIENT_SAUCE)
        constructor = self.wait_for_element(HomePageLocators.BURGER_CONSTRUCTOR)
        self.drag_and_drop_element(ingredient, constructor)

    @allure.step('Выбрать начинку для заказа')
    def add_filling(self):
        ingredient = self.wait_for_element(HomePageLocators.INGREDIENT_FILLING)
        constructor = self.wait_for_element(HomePageLocators.BURGER_CONSTRUCTOR)
        self.drag_and_drop_element(ingredient, constructor)

    @allure.step('Получить счетчик ингредиента')
    def get_ingredient_counter(self):
        self.wait_for_element(HomePageLocators.INGREDIENT_COUNTER_BUN)
        return self.get_text(HomePageLocators.INGREDIENT_COUNTER_BUN)

    @allure.step('Проверка невидимости модального окна')
    def is_modal_invisible(self):
        return self.wait_for_element_hide(HomePageLocators.MODAL)

    @allure.step('Проверка отображения модального окна')
    def is_modal_visible(self):
        return self.wait_for_element(HomePageLocators.MODAL)

    @allure.step('Получить детали ингредиента из модального окна')
    def get_ingredient_details(self):
        return {
            'name': self.get_text(IngredientModalLocators.INGREDIENT_NAME),
            'image': self.is_element_visible(IngredientModalLocators.INGREDIENT_IMAGE),
            'nutrition': self.get_text(IngredientModalLocators.NUTRITION_FACTS)
        }

    @allure.step('Кликнуть на кнопку "Оформить заказ"')
    def click_make_order(self):
        self.click_element(HomePageLocators.ORDER_BUTTON)

    @allure.step('Ждать появления модального окна с заказом')
    def wait_for_order_modal(self, timeout=10):
        return self.wait_for_element(HomePageLocators.MODAL, timeout)

    @allure.step('Получить номер заказа из модального окна')
    def get_order_number(self):
        order_number = self._extract_order_number()
        if order_number:
            return order_number
        else:
            raise Exception("Не удалось получить номер заказа.")

    def _extract_order_number(self):
        """
        Общий приватный метод для поиска номера заказа внутри модального окна
        """
        try:
            order_element = self.wait_for_element(HomePageLocators.ORDER_NUMBER, timeout=5)
            return order_element.text
        except Exception:
            # Иной способ поиска, если ORDER_NUMBER не найден
            modal = self.wait_for_element(HomePageLocators.MODAL)
            for element in modal.find_elements(By.TAG_NAME, "p"):
                text = element.text
                if text.isdigit() and len(text) > 3:
                    return text
        return None

    @allure.step('Закрыть модальное окно заказа')
    def close_order_modal(self):
        self.click_element(HomePageLocators.MODAL_CLOSE)

    @allure.step('Проверка оформления заказа')
    def can_make_order(self):
        order_button = self.wait_for_element(HomePageLocators.ORDER_BUTTON)
        return order_button.is_enabled()

    @allure.step('Проверка на наличие добавленных ингредиентов')
    def has_ingredients_in_constructor(self):
        try:
            fillings = self.find_elements(HomePageLocators.FILLINGS_SLOT)
            return len(fillings) > 0
        except Exception:
            return False

    @allure.step('Кликнуть на кнопку "Войти в аккаунт"')
    def click_login_button(self):
        self.click_element(HomePageLocators.LOGIN_BUTTON)

    @allure.step('Ожидание активации кнопки "Оформить заказ"')
    def wait_for_button_make_order(self, timeout=10):
        return self.wait_for_element(HomePageLocators.ORDER_BUTTON, timeout)