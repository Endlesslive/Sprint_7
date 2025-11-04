import pytest
import requests
import allure

@allure.feature('Создание курьера')
@allure.story('Успешное создание')
def test_create_courier_success(base_url, courier_data):
    resp = requests.post(f"{base_url}/courier", json=courier_data)
    assert resp.status_code == 201
    assert resp.json() == {"ok": True}
    login = requests.post(f"{base_url}/courier/login",
                          json={"login": courier_data["login"], "password": courier_data["password"]})
    assert login.status_code == 200
    courier_id = login.json()["id"]
    delete = requests.delete(f"{base_url}/courier/{courier_id}")
    assert delete.status_code in (200, 202, 204)

@allure.feature('Создание курьера')
@allure.story('Дубликат логина')
def test_create_courier_duplicate_login_returns_409(base_url, courier_data):
    first = requests.post(f"{base_url}/courier", json=courier_data)
    assert first.status_code == 201
    second = requests.post(f"{base_url}/courier", json=courier_data)
    assert second.status_code == 409

@allure.feature('Создание курьера')
@allure.story('Отсутствуют обязательные поля')
@pytest.mark.parametrize(
    "missing_field, expected_code",
    [
        pytest.param("login", 400, id="без_логина"),
        pytest.param("password", 400, id="без_пароля"),
    ],
)
def test_create_courier_without_required_field_returns_400(base_url, courier_data, missing_field, expected_code):
    payload = dict(courier_data)
    payload.pop(missing_field)
    resp = requests.post(f"{base_url}/courier", json=payload)
    assert resp.status_code == expected_code
