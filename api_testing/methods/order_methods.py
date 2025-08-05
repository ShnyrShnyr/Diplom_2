import allure
import requests
from api_testing.data import BASE_URL, ORDERS_URL


class OrderMethods:

    @staticmethod
    @allure.step("Создание заказа")
    def create_order(payload, token):
        response = requests.post(BASE_URL+ORDERS_URL, data=payload, headers=token)
        return response.status_code, response.text

    @staticmethod
    @allure.step("Формирование списка заказов пользователя")
    def get_orders(token:None):
        response = requests.get(BASE_URL+ORDERS_URL, headers=token)
        return response.status_code, response.text
