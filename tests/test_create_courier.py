import requests
import pytest
import allure

@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Курьер создаётся успешно")
    @allure.story("Успешное создание")
    def test_success(self, base_url, courier_payload):
        with allure.step("POST /courier — создаём курьера"):
            resp = requests.post(f"{base_url}/courier", json=courier_payload)
        with allure.step('Проверяем статус 201, тип JSON и тело {"ok": true}'):
            assert resp.status_code == 201
            assert resp.headers.get("Content-Type", "").startswith("application/json")
            body = resp.json()
            assert isinstance(body, dict)
            assert body == {"ok": True}  

    @allure.title("Конфликт при повторном логине")
    @allure.story("Дубликат логина")
    def test_duplicate_login_409(self, base_url, courier_payload, created_courier):
        with allure.step("POST /courier — повторная попытка с тем же логином"):
            resp = requests.post(f"{base_url}/courier", json=courier_payload)
        with allure.step("Проверяем статус 409 и структуру ошибки"):
            assert resp.status_code == 409  
            assert resp.headers.get("Content-Type", "").startswith("application/json")
            body = resp.json()
            assert isinstance(body, dict)
            assert ("message" in body) or ("error" in body)

    @allure.title("Ошибка 400 при отсутствии обязательных полей")
    @allure.story("Отсутствуют обязательные поля")
    @pytest.mark.parametrize(
        "missing_field, expected_code",
        [
            pytest.param("login", 400, id="без_логина"),
            pytest.param("password", 400, id="без_пароля"),
        ],
    )
    def test_without_required_field_400(self, base_url, courier_payload, missing_field, expected_code):
        with allure.step(f"Готовим payload без поля: {missing_field}"):
            payload = dict(courier_payload)
            payload.pop(missing_field)
        with allure.step("POST /courier — отправляем некорректные данные"):
            resp = requests.post(f"{base_url}/courier", json=payload)
        with allure.step(f"Проверяем статус {expected_code} и тело ошибки"):
            assert resp.status_code == expected_code
            assert resp.headers.get("Content-Type", "").startswith("application/json")
            body = resp.json()
            assert isinstance(body, dict)
            assert ("message" in body) or ("error" in body)
