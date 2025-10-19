import allure
from pages.base_page import BasePage
from locators.ingredient_modal_locators import IngredientModalLocators

class IngredientModalPage(BasePage):
    
    @allure.step('Отображение название ингредиента в модальном окне')
    def get_ingredient_name(self):
        try:
            return self.get_text(IngredientModalLocators.INGREDIENT_NAME)
        except Exception as e:
            allure.attach(str(e), name='Error getting ingredient name', attachment_type=allure.attachment_type.TEXT)
            raise

    @allure.step('Изображение ингредиента отображается')
    def has_ingredient_image(self):
        try:
            return self.is_element_visible(IngredientModalLocators.INGREDIENT_IMAGE)
        except Exception as e:
            allure.attach(str(e), name='Error checking ingredient image', attachment_type=allure.attachment_type.TEXT)
            return False

    @allure.step('Получение nutritional facts')
    def get_nutrition_facts(self):
        try:
            return self.get_text(IngredientModalLocators.NUTRITION_FACTS)
        except Exception as e:
            allure.attach(str(e), name='Error getting nutrition facts', attachment_type=allure.attachment_type.TEXT)
            return None