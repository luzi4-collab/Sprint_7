import requests
import random
import string

from data import DataForCreateCourier, DataForLogin, DataForCreateOrder
from url import URL

# метод замены параметра для создания
def modify_courier_for_create(key, value):
    body = DataForCreateCourier.COURIER_CREATE_DATA.copy()
    body[key] = value
    return body

# метод замены параметра для авторизации
def modify_courier_for_login(key, value):
    body = DataForLogin.COURIER_LOGIN_DATA.copy()
    body[key] = value
    return body

# метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

# мотод генерирует список, состоящий из логина, пароля, имени курьера
def generate_random_courier():
    # генерируем логин, пароль и имя курьера
    # создаём список, чтобы метод мог его вернуть
    random_courier = []
    # генерируем логин, пароль и имя курьера
    login = generate_random_string(10)
    random_courier.append(login)
    password = generate_random_string(10)
    random_courier.append(password)
    first_name = generate_random_string(10)
    random_courier.append(first_name)    
    return random_courier     

# метод регистрации нового курьера возвращает список из логина и пароля
# если регистрация не удалась, возвращает пустой список
def register_new_courier_and_return_login_password():

    # создаём список, чтобы метод мог его вернуть
    login_pass = []

    # генерируем логин, пароль и имя курьера
    random_courier = generate_random_courier()

    # собираем тело запроса
    payload = {
        "login": random_courier[0],
        "password": random_courier[1],
        "firstName": random_courier[2]
    }

    # отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response
    response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier', data=payload)

    # если регистрация прошла успешно (код ответа 201), добавляем в список логин и пароль курьера
    if response.status_code == 201:
        login_pass = random_courier

    # возвращаем список
    return login_pass

# метод регистрирует курьера и возвращает id курьера
def register_courier_and_return_id():
    # создание курьера
    requests.post(url=URL.COURIER_ENDPOINT, json=DataForCreateCourier.COURIER_CREATE_DATA)
    # регистрация курьера для получения id курьера
    courier_login_response = requests.post(url=URL.LOGIN_COURIER_ENDPOINT, json=DataForLogin.COURIER_LOGIN_DATA)
    courier_login_response_json = courier_login_response.json()
    courier_id = courier_login_response_json["id"]
    # возвращение courierId
    return courier_id

# метод создаёт заказ и возвращает id заказа
def create_order_and_return_id():
    # создание заказа и получение track
    order_create_response = requests.post(url=URL.ORDERS_ENDPOINT, json=DataForCreateOrder.ORDER_CREATE_DATA_GREY_COLOUR)
    order_create_response_json = order_create_response.json()
    order_track = order_create_response_json["track"]
    # получение заказа по track для получения id заказа
    order_data_response = requests.get(url=f"{URL.DATA_ORDER_ENDPOINT}?t={order_track}")
    order_data_response_json = order_data_response.json()
    order_id = order_data_response_json["order"]["id"]
    # возвращение orderId
    return order_id
