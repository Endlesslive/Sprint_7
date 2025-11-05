import requests
import pytest
import allure

@allure.feature("Создание заказа")
class TestCreateOrder:
    """Тесты для ручки создания заказа"""
    @allure.story("Проверка цветов самоката")
    @pytest.mark.parametrize(
        "color",
        [
            pytest.param(["BLACK"], id="только_черный"),
            pytest.param(["GREY"], id="только_серый"),
            pytest.param(["BLACK", "GREY"], id="оба_цвета"),
            pytest.param([], id="без_цвета"),
        ],
    )
    @allure.title("Создание заказа: цвета = {color}")
    def test_create_order_with_different_colors(self, base_url, color, order_payload_factory):
        with allure.step("Готовим тело запроса"):
            payload = order_payload_factory(color)
        with allure.step("POST /orders — создаём заказ"):
            resp = requests.post(f"{base_url}/orders", json=payload)
        with allure.step("Проверяем контракт ответа"):
            assert resp.status_code == 201
            assert resp.headers.get("Content-Type", "").startswith("application/json")
            body = resp.json()
            assert isinstance(body, dict)
            assert "track" in body and isinstance(body["track"], int)
