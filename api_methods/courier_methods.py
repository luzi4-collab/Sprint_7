# Методы работы с курьерами (Создание, Авторизация, Удаление)

import requests
import allure

from url import URL

class CourierMethods:

    @allure.step("Создание курьера")
    def create_courier(courier_data):
        return requests.post(url=URL.COURIER_ENDPOINT, json=courier_data)

    @allure.step("Авторизация курьера")
    def login_courier(courier_data):
        return requests.post(url=URL.LOGIN_COURIER_ENDPOINT, json=courier_data)

    @allure.step("Удаление курьера")
    def delete_courier(courier_data):
        response = CourierMethods.login_courier(courier_data)
        id = response.json()["id"]
        return requests.delete(url=f"{URL.COURIER_ENDPOINT}/{id}")
