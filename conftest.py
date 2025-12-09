import pytest
from helper import DataCreateUser
from user_funcyion import UserFunctions



@pytest.fixture
def create_user():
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
