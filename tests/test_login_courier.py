import pytest
import requests
import allure
from .helpers import generate_random_string

@allure.feature("Логин курьера")
class TestLoginCourier:
    """Тесты для ручки логина курьера"""

    @pytest.fixture
    def new_courier(self, base_url):
        with allure.step("Создаём курьера через POST /courier"):
            payload = {
                "login": generate_random_string(10),
                "password": generate_random_string(10),
                "firstName": generate_random_string(10),
            }
            resp = requests.post(f"{base_url}/courier", json=payload)
            resp.raise_for_status()
        yield payload
        with allure.step("Teardown: логинимся и удаляем курьера"):
            login = requests.post(
                f"{base_url}/courier/login",
                json={"login": payload["login"], "password": payload["password"]},
            )
            if login.ok and "id" in login.json():
                requests.delete(f"{base_url}/courier/{login.json()['id']}")

    @allure.title("Курьер может авторизоваться")
    @allure.story("Успешная авторизация")
    def test_courier_can_login(self, base_url, new_courier):
        with allure.step("POST /courier/login"):
            resp = requests.post(
                f"{base_url}/courier/login",
                json={"login": new_courier["login"], "password": new_courier["password"]},
                timeout=(3, 15),
            )
        with allure.step("Проверяем, что статус 200 и есть id"):
            assert resp.status_code == 200
            assert "id" in resp.json()

    @allure.title("Успешный логин возвращает числовой id")
    @allure.story("Успешный запрос возвращает id")
    def test_successful_login_returns_id(self, base_url, new_courier):
        with allure.step("POST /courier/login"):
            resp = requests.post(
                f"{base_url}/courier/login",
                json={"login": new_courier["login"], "password": new_courier["password"]},
                timeout=(3, 15),
            )
        with allure.step("Проверяем, что id — число"):
            assert isinstance(resp.json().get("id"), int)

    @allure.title("Ошибка при отсутствии обязательного поля: {missing_field}")
    @allure.story("Отсутствие обязательных полей")
    @pytest.mark.parametrize(
        "missing_field, expected_code",
        [
            pytest.param("login", 400, id="без_логина"),
            pytest.param("password", 400, id="без_пароля"),
        ],
    )
    @pytest.mark.flaky(reruns=2, reruns_delay=1, only_rerun=["ReadTimeoutError", "ReadTimeout"])
    def test_login_without_required_field_returns_error(self, base_url, missing_field, expected_code):
        with allure.step(f"Готовим payload без поля {missing_field}"):
            data = {"login": "testlogin", "password": "testpass"}
            data.pop(missing_field)
        with allure.step("POST /courier/login"):
            resp = requests.post(f"{base_url}/courier/login", json=data, timeout=(3, 20))
        with allure.step(f"Проверяем статус {expected_code}"):
            assert resp.status_code == expected_code, f"Got {resp.status_code}: {resp.text}"

    @allure.title("404 при неверном логине")
    @allure.story("Неверный логин")
    def test_login_with_wrong_login_returns_error(self, base_url):
        with allure.step("POST /courier/login с неверным логином"):
            resp = requests.post(
                f"{base_url}/courier/login",
                json={"login": "wronglogin123", "password": "password123"},
                timeout=(3, 15),
            )
        with allure.step("Проверяем статус 404"):
            assert resp.status_code == 404

    @allure.title("404 при неверном пароле")
    @allure.story("Неверный пароль")
    def test_login_with_wrong_password_returns_error(self, base_url, new_courier):
        with allure.step("POST /courier/login с неверным паролем"):
            resp = requests.post(
                f"{base_url}/courier/login",
                json={"login": new_courier["login"], "password": "wrongpassword"},
                timeout=(3, 15),
            )
        with allure.step("Проверяем статус 404"):
            assert resp.status_code == 404
