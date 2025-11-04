import requests
import allure

class TestGetOrders:
    """Тесты для ручки получения списка заказов"""
    @allure.feature('Список заказов')
    @allure.story('Получение списка')
    def test_get_orders_list_returns_orders(self, base_url):
        """В тело ответа возвращается список заказов"""
        response = requests.get(f'{base_url}/orders')
        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)
