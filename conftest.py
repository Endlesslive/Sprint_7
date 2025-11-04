# tests/conftest.py
import pytest
import requests
import random
import string

@pytest.fixture(scope="session")
def base_url():
    """Базовый URL для API"""
    return "https://qa-scooter.praktikum-services.ru/api/v1"

def _rand(n: int) -> str:
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(n))

@pytest.fixture
def courier_data():
    """Генерация данных для нового курьера"""
    return {
        "login": _rand(10),
        "password": _rand(10),
        "firstName": _rand(10),
    }

@pytest.fixture
def order_data():
    """Данные для создания заказа"""
    return {
        "firstName": "Иван",
        "lastName": "Петров",
        "address": "Москва, ул. Ленина, д. 1",
        "metroStation": 4,
        "phone": "+79001234567",
        "rentTime": 5,
        "deliveryDate": "2025-11-01",
        "comment": "Тестовый заказ",
    }

@pytest.fixture
def created_courier(base_url, courier_data):
    """Создаёт курьера и гарантированно удаляет после теста"""
    requests.post(f"{base_url}/courier", json=courier_data)
    yield courier_data
    try:
        login = requests.post(f"{base_url}/courier/login",
                              json={"login": courier_data["login"], "password": courier_data["password"]})
        if login.status_code == 200 and "id" in login.json():
            courier_id = login.json()["id"]
            requests.delete(f"{base_url}/courier/{courier_id}")
    except Exception:
        pass
