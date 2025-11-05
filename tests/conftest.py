
import pytest
import requests
from tests.helpers import generate_random_string
from tests.data import BASE_URL, DEFAULT_ORDER

@pytest.fixture(scope="session")
def base_url() -> str:
    """Базовый URL для API"""
    return BASE_URL

@pytest.fixture
def courier_payload() -> dict:
    """Формирование данных для нового курьера"""
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10),
    }

@pytest.fixture
def order_payload() -> dict:
    """Базовый payload заказа; копия, чтобы не мутировать константу"""
    return dict(DEFAULT_ORDER)

@pytest.fixture
def created_courier(base_url: str, courier_payload: dict):
    """Создаёт курьера перед тестом и удаляет после (teardown после yield)."""
    create = requests.post(f"{base_url}/courier", json=courier_payload, timeout=15)
    create.raise_for_status()
    yield courier_payload
    try:
        login = requests.post(
            f"{base_url}/courier/login",
            json={"login": courier_payload["login"], "password": courier_payload["password"]},
            timeout=15,
        )
        if login.ok:
            data = login.json() or {}
            courier_id = data.get("id")
            if courier_id:
                requests.delete(f"{base_url}/courier/{courier_id}", timeout=15)
    except requests.RequestException:
        pass
