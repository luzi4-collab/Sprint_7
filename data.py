# Данные для тетирования

# Валидные данные для создания курьера
class DataForCreateCourier:
    COURIER_CREATE_DATA = {
        "login" : "minakova_46fs-cohort",
        "password" : "123456poiuyt",
        "firstName" : "Vera"
    }

# Валидные данные для авторизации курьера
class DataForLogin:
    COURIER_LOGIN_DATA = {
        "login" : "minakova_46fs-cohort",
        "password" : "123456poiuyt"
    }

# Валидные данные для создания заказа
class DataForCreateOrder:
    # Валидные данные для создания заказа с чёрным цветом
    ORDER_CREATE_DATA_BLACK_COLOUR = {
        "firstName": "Василий",
        "lastName": "Козлов",
        "address": "Озёрная, 22",
        "metroStation": 2,
        "phone": "+7 234 567 89 01",
        "rentTime": 3,
        "deliveryDate": "2026-08-02",
        "comment": "Второй тестовый заказ",
        "color": [
            "BLACK"
        ]
    }
    # Валидные данные для создания заказа с серым цветом
    ORDER_CREATE_DATA_GREY_COLOUR = {
        "firstName": "Ирина",
        "lastName": "Печенева",
        "address": "Лесная, 11",
        "metroStation": 1,
        "phone": "+7 123 456 78 90",
        "rentTime": 2,
        "deliveryDate": "2026-08-01",
        "comment": "Первый тестовый заказ",
        "color": [
            "GREY"
        ]
    }
    # Валидные данные для создания заказа с двумя цветами: чёрным и серым
    ORDER_CREATE_DATA_BOTH_COLOURS = {
        "firstName": "Мария",
        "lastName": "Малышева",
        "address": "Речная, 33",
        "metroStation": 3,
        "phone": "+7 345 678 90 12",
        "rentTime": 4,
        "deliveryDate": "2026-08-03",
        "comment": "Третий тестовый заказ",
        "color": [
            "BLACK",
            "GREY"
        ]
    }
    # Валидные данные для создания заказа без указания цвета
    ORDER_CREATE_DATA_WITHOUT_COLOUR = {
        "firstName": "Мария",
        "lastName": "Малышева",
        "address": "Речная, 33",
        "metroStation": 3,
        "phone": "+7 678 901 23 45",
        "rentTime": 5,
        "deliveryDate": "2026-08-04",
        "comment": "Четвёртый тестовый заказ",
        "color": []
    }

class DataForOrderList:
    ORDER_LIST_COURIER = "1"
    ORDER_LIST_NEAREST_STATION = "1"
