import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import ElementClickInterceptedException
from seletools.actions import drag_and_drop

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Ожидаем появления элемента {locator}')
    def wait_for_element(self, locator, timeout=10):

        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step('Кликаем по элементу {locator}')
    def click_element(self, locator):
 
        element = self.driver.find_element(*locator)
        try:
            element.click()
        except ElementClickInterceptedException:
            # Если возникли проблемы с перекрытием, используем JavaScript
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step('Получить текст из элемента {locator}')
    def get_text(self, locator):

        return self.wait_for_element(locator).text

    @allure.step('Прокрутка к элементу {locator}')
    def scroll_to_element(self, locator):
        # Ждём появления элемента, затем прокручиваем до него
        element = self.wait_for_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step('Проверка видимости элемента {locator}')
    def is_element_visible(self, locator, timeout=5):
        try:
            self.wait_for_element(locator, timeout)
            return True
        except:
            return False

    @allure.step('Ждём исчезновения элемента {locator}')
    def wait_for_element_hide(self, locator):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.invisibility_of_element_located(locator)
            )
            return True
        except:
            return False

    @allure.step('Получить текущий URL')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Поиск элементов по локатору')
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step('Перетащить элемент из source в target')
    def drag_and_drop_element(self, source, target):
        drag_and_drop(self.driver, source, target)

    @allure.step('Вводим текст в поле {locator}')
    def send_keys_to_input(self, locator, keys):
        element = self.driver.find_element(*locator)
        element.clear()
        element.send_keys(keys)