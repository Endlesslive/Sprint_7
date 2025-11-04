import pytest
import requests
import allure

class TestCreateOrder:
    """Тесты для ручки создания заказа"""
    @allure.feature('Создание заказа')
    @allure.story('Проверка цветов самоката')
    @pytest.mark.parametrize("color", [
        pytest.param(["BLACK"], id="только_черный"),
        pytest.param(["GREY"], id="только_серый"),
        pytest.param(["BLACK", "GREY"], id="оба_цвета"),
        pytest.param([], id="без_цвета")
    ])
    def test_create_order_with_different_colors(self, base_url, color):
        """Можно указать один из цветов, оба или совсем не указывать"""
        payload = {
            "firstName": "Иван",
            "lastName": "Петров",
            "address": "Москва, ул. Ленина, д. 1",
            "metroStation": 4,
            "phone": "+79001234567",
            "rentTime": 5,
            "deliveryDate": "2025-11-01",
            "comment": "Тестовый заказ",
            "color": color
        }
        response = requests.post(f'{base_url}/orders', json=payload)
        assert response.status_code == 201
        assert "track" in response.json()
