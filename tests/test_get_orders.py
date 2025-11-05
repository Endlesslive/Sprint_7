import requests
import allure


@allure.feature("Список заказов")
class TestGetOrders:
    """Тесты для ручки получения списка заказов"""
    @allure.story("Получение списка")
    @allure.title("Список заказов: 200, JSON и массив orders")
    def test_get_orders_list_returns_orders(self, base_url):
        with allure.step("GET /orders"):
            resp = requests.get(f"{base_url}/orders")
        with allure.step("Проверяем статус, заголовки и структуру JSON"):
            assert resp.status_code == 200
            assert resp.headers.get("Content-Type", "").startswith("application/json")
            data = resp.json()
            assert isinstance(data, dict)
            assert "orders" in data
            assert isinstance(data["orders"], list)