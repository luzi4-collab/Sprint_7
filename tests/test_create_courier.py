# Тесты создания курьера

# Задание:
# 1. Создание курьера
# Проверь:
# курьера можно создать;
# нельзя создать двух одинаковых курьеров;
# чтобы создать курьера, нужно передать в ручку все обязательные поля;
# запрос возвращает правильный код ответа;
# успешный запрос возвращает {"ok":true};
# если одного из полей нет, запрос возвращает ошибку;
# если создать пользователя с логином, который уже есть, возвращается ошибка.


import pytest
import allure

from data import DataForCreateCourier, DataForLogin
from helpers import register_new_courier_and_return_login_password, modify_courier_for_create, generate_random_courier
from api_methods.courier_methods import CourierMethods

class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self):
        response = CourierMethods.create_courier(DataForCreateCourier.COURIER_CREATE_DATA)
        assert response.status_code == 201, f"Ожидали статус 201, но получили {response.status_code}"
        assert response.json()["ok"] == True
        # удаление созданного курьера
        CourierMethods.delete_courier(DataForLogin.COURIER_LOGIN_DATA)

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_can_not_create_two_identical_couriers(self):
        random_courier = register_new_courier_and_return_login_password()
        payload = {
            "login": random_courier[0],
            "password": random_courier[1],
            "firstName": random_courier[2]
        }
        response = CourierMethods.create_courier(payload)
        assert response.status_code == 409, f"Ожидали статус 409, но получили {response.status_code}"
        assert response.json()["message"] == "Этот логин уже используется"
        # удаление созданного курьера
        payload_for_delete = {
            "login": random_courier[0],
            "password": random_courier[1]
        }
        CourierMethods.delete_courier(payload_for_delete)

    @allure.title("Нельзя создать курьера, если в запросе передан пустой логин")
    def test_can_not_create_courier_with_empty_login(self):
        random_courier = generate_random_courier()
        payload = {
            "login": "",
            "password": random_courier[1],
            "firstName": random_courier[2]
        }
        response = CourierMethods.create_courier(payload)
        assert response.status_code == 400, f"Ожидали статус 400, но получили {response.status_code}"
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"
        
    @allure.title("Нельзя создать курьера, если в запросе не передан логин")
    def test_can_not_create_courier_with_no_login(self):
        random_courier = generate_random_courier()
        payload = {
            "password": random_courier[1],
            "firstName": random_courier[2]
        }
        response = CourierMethods.create_courier(payload)
        assert response.status_code == 400, f"Ожидали статус 400, но получили {response.status_code}"
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

    @allure.title("Нельзя создать курьера, если в запросе передан пустой пароль")
    def test_can_not_create_courier_with_empty_password(self):
        random_courier = generate_random_courier()
        payload = {
        "login": random_courier[0],
        "password": "",
        "firstName": random_courier[2]
    }
        response = CourierMethods.create_courier(payload)
        assert response.status_code == 400, f"Ожидали статус 400, но получили {response.status_code}"
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

    @allure.title("Нельзя создать курьера, если в запросе не передан пароль")
    def test_can_not_create_courier_with_no_password(self):
        random_courier = generate_random_courier()
        payload = {
        "login": random_courier[0],
        "firstName": random_courier[2]
    }
        response = CourierMethods.create_courier(payload)
        assert response.status_code == 400, f"Ожидали статус 400, но получили {response.status_code}"
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

    @allure.title("Можно создать курьера, если в запросе передан пустое имя")
    def test_can_create_courier_with_empty_firstName(self):
        random_courier = generate_random_courier()
        payload = {
            "login": random_courier[0],
            "password": random_courier[1],
            "firstName": ""
        }
        response = CourierMethods.create_courier(payload)
        assert response.status_code == 201, f"Ожидали статус 201, но получили {response.status_code}"
        assert response.json()["ok"] == True
        # удаление созданного курьера
        payload_for_delete = {
            "login": random_courier[0],
            "password": random_courier[1]
        }
        CourierMethods.delete_courier(payload_for_delete)

    @allure.title("Можно создать курьера, если в запросе не передано имя")
    def test_can_create_courier_with_no_firstName(self):
        random_courier = generate_random_courier()
        payload = {
            "login": random_courier[0],
            "password": random_courier[1],
        }
        response = CourierMethods.create_courier(payload)
        assert response.status_code == 201, f"Ожидали статус 201, но получили {response.status_code}"
        assert response.json()["ok"] == True
        # удаление созданного курьера
        payload_for_delete = {
            "login": random_courier[0],
            "password": random_courier[1]
        }
        CourierMethods.delete_courier(payload_for_delete)

    @allure.title("Нельзя создать курьера, если в запросе передан логин, существующий в системе")
    def test_can_not_create_courier_with_existed_login(self):
        random_courier = CourierMethods.create_courier(DataForCreateCourier.COURIER_CREATE_DATA)
        changed_courier = modify_courier_for_create("password", "654321poiuyt")
        response = CourierMethods.create_courier(changed_courier)
        assert response.status_code == 409, f"Ожидали статус 409, но получили {response.status_code}"
        assert response.json()["message"] == "Этот логин уже используется"
        # удаление созданного курьера
        payload_for_delete = {
            "login": random_courier[0],
            "password": random_courier[1]
        }
        CourierMethods.delete_courier(payload_for_delete)
