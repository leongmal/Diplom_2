import pytest
from helper import DataCreateUser
from user_function import UserFunctions
from data import DataResponse
import allure


class TestCreateUser:
    @allure.title("Создание пользователя, универсального")
    def test_create_user_unique(self, delete_user, request):
        user_body = DataCreateUser.generate_body()
        response = UserFunctions.created_user(user_body)
        token = response.json()["accessToken"]
        request.node.funcargs["delete_user"] = token
        actual_body = response.json()
        assert response.status_code == 200
        assert actual_body["success"] is True

    @allure.title('Создание уже зарегистрированного пользователя')
    def test_creating_registered_user(self, created_user):
        token, user_body = created_user
        response = UserFunctions.created_user(user_body)
        expected_body = DataResponse.CREATE_REGISTERED_USER
        actual_body = response.json()
        assert response.status_code == 403
        assert actual_body == expected_body


    @pytest.mark.parametrize('email, password, name',[['', 34567, 'anTon'],['market@yandex.ru', '', 'anTon'],['karlson@yandex.ru', 76543, '']])
    @allure.title('Создание пользователя с одним пустым полем')
    def test_create_user_without_field_filled(self, email, password, name):
        user_body = {"email": email, "password": password, "name": name}
        response = UserFunctions.created_user(user_body)
        expected_body = DataResponse.CREATE_USER_WITHOUT_FIELD_FILLED
        actual_body = response.json()
        assert response.status_code == 403
        assert actual_body == expected_body
