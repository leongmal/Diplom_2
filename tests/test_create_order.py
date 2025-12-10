from data import Ingredients, DataResponse
from order_method import OrderMethods
import allure


class TestCreateOrder:
    @allure.title('Cоздание заказа с авторизацией  с ингредиентами')
    def test_successful_creating_order(self, created_user):
        token, user_body = created_user
        order_body = Ingredients.ingredients_body()
        response = OrderMethods.created_order(order_body, token)
        actual_body = response.json()
        assert response.status_code == 200
        assert actual_body["success"] is True

    @allure.title('Создания заказа без авторизации')
    def test_error_created_order_not_authorization(self, created_user):
        token = ''
        order_body = Ingredients.ingredients_body()
        response = OrderMethods.created_order(order_body, token)
        actual_body = response.json()
        assert response.status_code == 200
        assert actual_body["success"] is True

    @allure.title('Создание заказа без ингредиентов')
    def test_creating_order_not_ingredients(self, created_user):
        token, user_body = created_user
        order_body = Ingredients.BODY_NOT_INGREDIENTS
        response = OrderMethods.created_order(order_body, token)
        actual_body = response.json()
        expected_body = DataResponse.ORDER_WITHOUT_INGREDIENTS
        assert response.status_code == 400
        assert actual_body == expected_body

    @allure.title('Создание заказа с невалидным хешом ингредиента')
    def test_creating_order_with_invalid_hash_ingredient(self, created_user):
        token, user_body = created_user
        order_body = Ingredients.BODY_INVALID_HASH_INGREDIENT
        response = OrderMethods.created_order(order_body, token)
        assert response.status_code == 500
