BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"

DEFAULT_ORDER = {
    "firstName": "Иван",
    "lastName": "Петров",
    "address": "Москва, ул. Ленина, д. 1",
    "metroStation": 4,
    "phone": "+79001234567",
    "rentTime": 5,
    "deliveryDate": "2025-11-01",
    "comment": "Тестовый заказ",
}

VALID_COLORS = ["BLACK", "GREY"]

def make_order(**overrides) -> dict:
    """Возвращает копию базового заказа с переопределёнными полями."""
    payload = dict(DEFAULT_ORDER)
    payload.update(overrides)
    return payload
