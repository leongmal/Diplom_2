import pytest
from helper import DataCreateUser
from user_function import UserFunctions
from order_method import OrderMethods
from data import Ingredients



@pytest.fixture
def created_user():
    user_body = DataCreateUser.generate_body()
    body = UserFunctions.created_user(user_body)
    token = body.json()["accessToken"]
    yield token, user_body
    UserFunctions.delete_user(token)


@pytest.fixture
def delete_user(request):
    token = None
    yield token
    UserFunctions.delete_user(token)


@pytest.fixture
def creating_user_and_order(created_user):
    user_body = DataCreateUser.generate_body()
    body = UserFunctions.created_user(user_body)
    token = body.json()["accessToken"]
    order_body = Ingredients.ingredients_body()
    OrderMethods.created_order(order_body, token)
    yield  token
    UserFunctions.delete_user(token)
