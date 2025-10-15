from selenium.webdriver.common.by import By

class IngredientModalLocators:
    """
    Локаторы элементов модального окна с деталями ингредиента
    """

    MODAL_TITLE = (By.CLASS_NAME, "Modal_modal__title__2FPXy")           # Заголовок модального окна
    INGREDIENT_DETAILS = (By.CLASS_NAME, "Modal_modal__content__2k8Uw")  # Контент с описанием ингредиента
    INGREDIENT_NAME = (By.CLASS_NAME, "text text_type_main-medium")      # Название ингредиента
    INGREDIENT_IMAGE = (By.CLASS_NAME, "Modal_modal__image__3FVIX")      # Изображение ингредиента
    NUTRITION_FACTS = (By.CLASS_NAME, "BurgerIngredient_details__2OYkY") # Факты о питании