import pytest
from helper import DataCreateUser
from user_funcyion import UserFunctions


class TestCreateUser:

    def test_create_user_unique(self, delete_user, request):
        user_body = DataCreateUser.generate_body()
        response = UserFunctions.created_user(user_body)
        token = response.json()["accessToken"]
        request.node.funcargs["delete_user"] = token
        actual_body = response.json()

        assert response.status_code == 200
        assert actual_body["success"] is True
