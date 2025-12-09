import requests
from data import Url
import allure


class OrderMethods:

    @staticmethod
    @allure.step('Создание заказа')
    def created_order(body, token):
        header = {"Authorization": token}
        return requests.post(f'{Url.BASE_URL}{Url.CREATED_ORDER}', headers=header, json=body)

    @staticmethod
    @allure.step('Получение заказа пользователя')
    def get_orders_user(token):
        header = {"Authorization": token}
        return requests.get(f'{Url.BASE_URL}{Url.GET_ORDERS_USER}', headers=header)
