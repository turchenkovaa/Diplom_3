import pytest
import requests
import json
from selenium import webdriver
from config.urls import Urls
from config.generator import generate_unique_email

@pytest.fixture(params=['chrome', 'firefox'])
def setup_driver(request):
    """
    Фикстура инициализирует WebDriver для Chrome или Firefox и закрывает его после теста
    """

    if request.param == 'chrome':
        driver = webdriver.Chrome()
    elif request.param == 'firefox':
        driver = webdriver.Firefox()
    else:
        raise ValueError(f"Unsupported browser: {request.param}")
    
    driver.get(Urls.BASE_URL)
    driver.maximize_window()
    
    yield driver
    
    driver.quit()


@pytest.fixture
def create_and_delete_user():
    """
    Фикстура для создания пользователя перед тестом и его удаления после

    """
    email = generate_unique_email()
    password = "password123"
    name = "Test User"
    
    payload = {
        'email': email,
        'password': password,
        'name': name
    }
    
    # Создаем пользователя
    response = requests.post(Urls.REGISTR_URL, json=payload)
    response.raise_for_status()

    yield email, password  # Передаем данные в тест
    
    # Авторизуемся для получения токена удаления
    login_payload = {
        'email': email,
        'password': password,
    }
    login_response = requests.post(Urls.LOGIN_URL, json=login_payload)
    login_response.raise_for_status()
    
    response_data = login_response.json()
    access_token = response_data.get("accessToken")
    
    if access_token and access_token.startswith("Bearer "):
        token = access_token[len("Bearer "):]
        headers = {"Authorization": f"Bearer {token}"}
        # Отправляем запрос на удаление пользователя
        del_response = requests.delete(Urls.DELETE_URL, headers=headers)
        del_response.raise_for_status()
