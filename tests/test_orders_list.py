# Тесты получения списка заказов

# Задание:
# 4. Список заказов
# Проверь, что в тело ответа возвращается список заказов.


import pytest
import allure

from data import DataForLogin
from helpers import register_courier_and_return_id, create_order_and_return_id
from api_methods.order_methods import OrderMethods
from api_methods.courier_methods import CourierMethods

class TestOrderList:

    @allure.title("Получение списка заказов курьера")
    def test_order_list_courier(self):
        # создание заказа и получение его id
        order_id = create_order_and_return_id()
        # создание и регистрация курьера
        courier_id = register_courier_and_return_id()
        # принятие заказа курьером
        OrderMethods.accept_order(order_id,courier_id)
        # получение списка заказа курьера и проверка ответа
        order_list_response = OrderMethods.order_list_courier(courier_id)
        assert order_list_response.status_code == 200, f"Ожидали статус 200, но получили {order_list_response.status_code}"
        order_list_response_json = order_list_response.json()
        assert "orders" in order_list_response_json, f"Ожидали наличие массива order в ответе, но массив отсутствует"
        assert order_list_response_json["orders"], f"Ожидали корректный массив order в ответе, но получили пустой или некорректный"
        # завершение заказа
        OrderMethods.finish_order(order_id)
        # удаление курьера
        CourierMethods.delete_courier(DataForLogin.COURIER_LOGIN_DATA)


    @allure.title("Получение списка заказов курьера у станции метро")
    def test_order_list_courier_nearest_station(self):
        # создание заказа и получение его id
        order_id = create_order_and_return_id()
        # создание и регистрация курьера
        courier_id = register_courier_and_return_id()
        # принятие заказа курьером
        OrderMethods.accept_order(order_id,courier_id)
        # получение списка заказов курьера и проверка ответа
        order_list_response = OrderMethods.order_list_courier_nearest_station(courier_id)
        assert order_list_response.status_code == 200, f"Ожидали статус 200, но получили {order_list_response.status_code}"
        order_list_response_json = order_list_response.json()
        assert "orders" in order_list_response_json, f"Ожидали наличие массива order в ответе, но массив отсутствует"
        assert order_list_response_json["orders"], f"Ожидали корректный массив order в ответе, но получили пустой или некорректный"
        # завершение заказа
        OrderMethods.finish_order(order_id)
        # удаление курьера
        CourierMethods.delete_courier(DataForLogin.COURIER_LOGIN_DATA)

    @allure.title("Получение списка 10 заказов, доступных для взятия курьером")
    def test_order_list_ten_free_orders(self):
        # получение списка заказов и проверка ответа
        order_list_response = OrderMethods.order_list_ten_free_orders()
        assert order_list_response.status_code == 200, f"Ожидали статус 200, но получили {order_list_response.status_code}"
        order_list_response_json = order_list_response.json()
        assert "orders" in order_list_response_json, f"Ожидали наличие массива order в ответе, но массив отсутствует"
        assert order_list_response_json["orders"], f"Ожидали корректный массив order в ответе, но получили пустой или некорректный"
        
    @allure.title("Получение списка 10 заказов, доступных для взятия курьером возле станции метро")
    def test_order_list_ten_free_orders_nearest_station(self):
        # получение списка заказа курьера и проверка ответа
        order_list_response = OrderMethods.order_list_ten_free_orders_nearest_station()
        assert order_list_response.status_code == 200, f"Ожидали статус 200, но получили {order_list_response.status_code}"
        order_list_response_json = order_list_response.json()
        assert "orders" in order_list_response_json, f"Ожидали наличие массива order в ответе, но массив отсутствует"
        assert order_list_response_json["orders"], f"Ожидали корректный массив order в ответе, но получили пустой или некорректный"
