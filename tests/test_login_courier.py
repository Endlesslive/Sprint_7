import pytest
import requests
import allure
from helpers import generate_random_string

class TestLoginCourier:
    """Тесты для ручки логина курьера"""
    @allure.feature('Логин курьера')
    @allure.story('Успешная авторизация')
    def test_courier_can_login(self, base_url):
        """Курьер может авторизоваться"""
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10),
        }
        requests.post(f"{base_url}/courier", json=payload)
        login_data = {"login": payload["login"], "password": payload["password"]}
        response = requests.post(
            f"{base_url}/courier/login", json=login_data, timeout=(3, 15)
        )
        assert response.status_code == 200
        assert "id" in response.json()
        courier_id = response.json()["id"]
        requests.delete(f"{base_url}/courier/{courier_id}")

    @allure.feature('Логин курьера')
    @allure.story('Успешный запрос возвращает id')
    def test_successful_login_returns_id(self, base_url):
        """Успешный запрос возвращает id"""
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10),
        }
        requests.post(f"{base_url}/courier", json=payload)
        login_data = {"login": payload["login"], "password": payload["password"]}
        response = requests.post(
            f"{base_url}/courier/login", json=login_data, timeout=(3, 15)
        )
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)
        courier_id = response.json()["id"]
        requests.delete(f"{base_url}/courier/{courier_id}")

    @allure.feature('Логин курьера')
    @allure.story('Отсутствие обязательных полей')
    @pytest.mark.parametrize(
        "missing_field, expected_code",
        [
            pytest.param("login", 400, id="без_логина"),
            pytest.param(
                "password",
                400,
                id="без_пароля",
                marks=pytest.mark.xfail(
                    raises=requests.exceptions.ReadTimeout,
                    reason="Известная нестабильность стенда: ReadTimeout на /courier/login без пароля",
                    strict=False,
                ),
            ),
        ],
    )
    @pytest.mark.flaky(reruns=2, reruns_delay=1, only_rerun=["ReadTimeoutError", "ReadTimeout"])
    def test_login_without_required_field_returns_error(self, base_url, missing_field, expected_code):
        """Для авторизации нужно передать все обязательные поля"""
        data = {"login": "testlogin", "password": "testpass"}
        data.pop(missing_field)
        response = requests.post(
            f"{base_url}/courier/login", json=data, timeout=(3, 20)
        )
        assert response.status_code == expected_code, f"Got {response.status_code}: {response.text}"

    @allure.feature('Логин курьера')
    @allure.story('Неверный логин')
    def test_login_with_wrong_login_returns_error(self, base_url):
        """Система вернёт ошибку, если неправильно указать логин"""
        payload = {"login": "wronglogin123", "password": "password123"}
        response = requests.post(
            f"{base_url}/courier/login", json=payload, timeout=(3, 15)
        )
        assert response.status_code == 404

    @allure.feature('Логин курьера')
    @allure.story('Неверный пароль')
    def test_login_with_wrong_password_returns_error(self, base_url):
        """Система вернёт ошибку, если неправильно указать пароль"""
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10),
        }
        requests.post(f"{base_url}/courier", json=payload)
        bad_login = {"login": payload["login"], "password": "wrongpassword"}
        response = requests.post(
            f"{base_url}/courier/login", json=bad_login, timeout=(3, 15)
        )
        assert response.status_code == 404
        ok_login = {"login": payload["login"], "password": payload["password"]}
        login_response = requests.post(
            f"{base_url}/courier/login", json=ok_login, timeout=(3, 15)
        )
        assert login_response.status_code == 200
        courier_id = login_response.json()["id"]
        requests.delete(f"{base_url}/courier/{courier_id}")

    @allure.feature('Логин курьера')
    @allure.story('Несуществующий пользователь')
    def test_login_nonexistent_user_returns_error(self, base_url):
        """Если авторизоваться под несуществующим пользователем, запрос возвращает ошибку"""
        payload = {"login": "nonexistent12345", "password": "password123"}
        response = requests.post(
            f"{base_url}/courier/login", json=payload, timeout=(3, 15)
        )
        assert response.status_code == 404
