# 3. Создание заказа
# Проверь, что, когда создаёшь заказ:
# можно указать один из цветов — BLACK или GREY;
# можно указать оба цвета;
# можно совсем не указывать цвет;
# тело ответа содержит track.
# Чтобы протестировать создание заказа, нужно использовать параметризацию.
# 4. Список заказов
# Проверь, что в тело ответа возвращается список заказов.

# Методы работы с заказами (Создание, Получение списка заказов)

import requests
import allure
import json

from url import URL
from data import DataForOrderList

class OrderMethods:

    @allure.step("Создание заказа")
    def create_order(order_data):
        return requests.post(url=URL.ORDERS_ENDPOINT, json=order_data)
    
    @allure.step("Отмена заказа")
    def cancel_order(order_data):
        return requests.put(url=f"{URL.CANCEL_ORDER_ENDPOINT}?track={order_data}")

    @allure.step("Завершение заказа")
    def finish_order(order_data):
        return requests.put(url=f"{URL.FINISH_ORDER_ENDPOINT}/{order_data}")

    @allure.step("Получение заказа по номеру")
    def data_order(order_data):
        return requests.get(url=f"{URL.DATA_ORDER_ENDPOINT}?t={order_data}")

    @allure.step("Принятие заказа курьером")
    def accept_order(order_data,courier_data):
     #   print(f"{URL.ACCEPT_ORDER_ENDPOINT}/{order_data}?courierId={courier_data}")
        return requests.put(url=f"{URL.ACCEPT_ORDER_ENDPOINT}/{order_data}?courierId={courier_data}")

    @allure.step("Получение списка заказов курьера")
    def order_list_courier(courier_data):
        return requests.get(url=f"{URL.ORDERS_ENDPOINT}?courierId={courier_data}")

    @allure.step("Получение списка заказов курьера у станции метро")
    def order_list_courier_nearest_station(courier_data):
        return requests.get(url=f"{URL.ORDERS_ENDPOINT}?courierId={courier_data}&nearestStation=[{json.dumps(DataForOrderList.ORDER_LIST_NEAREST_STATION)}]")
    
    @allure.step("Получение списка из 10 заказов, доступных для взятия курьером")
    def order_list_ten_free_orders():
        return requests.get(url=f"{URL.ORDERS_ENDPOINT}?limit=10&page=0")

    @allure.step("Получение списка из 10 заказов, доступных для взятия курьером возле станции метро")
    def order_list_ten_free_orders_nearest_station():
        return requests.get(url=f"{URL.ORDERS_ENDPOINT}?limit=10&page=0&nearestStation=[{json.dumps(DataForOrderList.ORDER_LIST_NEAREST_STATION)}]")
    