# Тесты регистрации курьера

# Задание:
# 2. Логин курьера
# Проверь:
# курьер может авторизоваться;
# для авторизации нужно передать все обязательные поля;
# система вернёт ошибку, если неправильно указать логин или пароль;
# если какого-то поля нет, запрос возвращает ошибку;
# если авторизоваться под несуществующим пользователем, запрос возвращает ошибку;
# успешный запрос возвращает id.


import pytest
import allure

from data import DataForCreateCourier, DataForLogin
from helpers import register_new_courier_and_return_login_password, generate_random_courier
from api_methods.courier_methods import CourierMethods

class TestLoginCourier:

    @allure.title("Успешная регистрация курьера")
    def test_login_courier_success(self):
        # создание курьера
        CourierMethods.create_courier(DataForCreateCourier.COURIER_CREATE_DATA)
        # регистрация созданного курьера
        response = CourierMethods.login_courier(DataForLogin.COURIER_LOGIN_DATA)
        # проверка ответа
        assert response.status_code == 200, f"Ожидали статус 200, но получили {response.status_code}"
        response_json = response.json()
        assert "id" in response_json, f"Ожидали наличие параметра id в ответе, но параметр отсутствует"
        assert response_json["id"], f"Ожидали корректный параметр id в ответе, но получили пустой или некорректный"
        # удаление созданного курьера
        CourierMethods.delete_courier(DataForLogin.COURIER_LOGIN_DATA)

    @allure.title("Нельзя авторизоваться, если в запросе передан пустой логин")
    def test_can_not_login_courier_with_empty_login(self):
        # создание курьера
        random_courier = register_new_courier_and_return_login_password()
        # регистрация созданного курьера
        payload = {
            "login": "",
            "password": random_courier[1]
        }
        response = CourierMethods.login_courier(payload)
        # проверка ответа
        assert response.status_code == 400, f"Ожидали статус 400, но получили {response.status_code}"
        assert response.json()["message"] == "Недостаточно данных для входа"
        # удаление созданного курьера
        payload_for_delete = {
            "login": random_courier[0],
            "password": random_courier[1]
        }
        CourierMethods.delete_courier(payload_for_delete)
        
    @allure.title("Нельзя авторизоваться, если в запросе не передан логин")
    def test_can_not_login_courier_with_no_login(self):
        # создание курьера
        random_courier = register_new_courier_and_return_login_password()
        # регистрация созданного курьера
        payload = {
            "password": random_courier[1]
        }
        response = CourierMethods.login_courier(payload)
        # проверка ответа
        assert response.status_code == 400, f"Ожидали статус 400, но получили {response.status_code}"
        assert response.json()["message"] == "Недостаточно данных для входа"
        # удаление созданного курьера
        payload_for_delete = {
            "login": random_courier[0],
            "password": random_courier[1]
        }
        CourierMethods.delete_courier(payload_for_delete)

    @allure.title("Нельзя авторизоваться, если в запросе передан пустой пароль")
    def test_can_not_login_courier_with_empty_password(self):
        # создание курьера
        random_courier = register_new_courier_and_return_login_password()
        # регистрация созданного курьера
        payload = {
            "login": random_courier[0],
            "password": ""
        }
        response = CourierMethods.login_courier(payload)
        # проверка ответа
        assert response.status_code == 400, f"Ожидали статус 400, но получили {response.status_code}"
        assert response.json()["message"] == "Недостаточно данных для входа"
        # удаление созданного курьера
        payload_for_delete = {
            "login": random_courier[0],
            "password": random_courier[1]
        }
        CourierMethods.delete_courier(payload_for_delete)

    @allure.title("Нельзя авторизоваться, если в запросе передан несуществующий курьер")
    def test_can_not_login_non_existent_courier(self):
        # создание курьера
        random_courier = generate_random_courier()
        # регистрация созданного курьера
        payload = {
            "login": random_courier[0],
            "password": random_courier[1]
        }
        response = CourierMethods.login_courier(payload)
        # проверка ответа
        assert response.status_code == 404, f"Ожидали статус 404, но получили {response.status_code}"
        assert response.json()["message"] == "Учетная запись не найдена"
        