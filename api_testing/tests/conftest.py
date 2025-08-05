import pytest
from api_testing.methods.user_methods import UserMethods
from api_testing.data import USER_LOGIN_DATA

@pytest.fixture()
def take_access_token():
    response = UserMethods().auth_user(USER_LOGIN_DATA)
    token = response.json()["accessToken"]
    access_token = {'Authorization': token}
    return access_token

# залогиниться и забрать id курьера и токен авторизации, после этого пользователя удалить
@pytest.fixture()
def user():
    _, __, response = UserMethods().register_new_user_and_return_login_password()
    token = response.json()['accessToken']
    token_dict = {'Authorization': token}
    yield response, token_dict
    UserMethods().delete_user(token_dict)