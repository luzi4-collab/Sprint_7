# Тесты создания заказа

# Задание:
# 3. Создание заказа
# Проверь, что, когда создаёшь заказ:
# можно указать один из цветов — BLACK или GREY;
# можно указать оба цвета;
# можно совсем не указывать цвет;
# тело ответа содержит track.
# Чтобы протестировать создание заказа, нужно использовать параметризацию.

import pytest
import allure

from data import DataForCreateOrder
from api_methods.order_methods import OrderMethods

class TestCreateOrder:

    @pytest.mark.parametrize(
            "data_body",
            [
                (DataForCreateOrder.ORDER_CREATE_DATA_GREY_COLOUR),
                (DataForCreateOrder.ORDER_CREATE_DATA_BLACK_COLOUR),
                (DataForCreateOrder.ORDER_CREATE_DATA_BOTH_COLOURS),
                (DataForCreateOrder.ORDER_CREATE_DATA_WITHOUT_COLOUR)
            ]
    )
    @allure.title("Успешное создание заказа")
    def test_create_order_success(self,data_body):
        response = OrderMethods.create_order(data_body)
        assert response.status_code == 201, f"Ожидали статус 201, но получили {response.status_code}"
        response_json = response.json()
        assert "track" in response_json, f"Ожидали наличие параметра track в ответе, но параметр отсутствует"
        assert response_json["track"], f"Ожидали корректный параметр track в ответе, но получили пустой или некорректный"
        payload = response_json["track"]
        # отмена созданного заказа
        OrderMethods.cancel_order(payload)
