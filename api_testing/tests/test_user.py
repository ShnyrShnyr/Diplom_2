import allure
import pytest

from api_testing.data import USER_REGISTER_RESPONSE_EXPECTED, USER_REGISTER_DATA, USER_ALREADY_EXISTS, USER_LOGIN_DATA, \
    USER_REGISTER_DATA_WITHOUT_NAME, USER_AUTH_RESPONSE_EXPECTED, USER_WRONG_LOGIN_DATA, \
    USER_AUTH_WITH_WRONG_DATA_RESPONSE_EXPECTED, USER_WRONG_PASSWORD_DATA, USER_PATCH_DATA, \
    RESPONSE_USER_PATCH_DATA_WITHOUT_TOKEN
from api_testing.methods.user_methods import UserMethods

@allure.description("Проверка регистрации пользователей")
class TestRegisterUser:
    @allure.title("Проверка статуса кода и тела ответа")
    def test_create_user(self, user):
        response, _  = user
        assert response.status_code == 200 and USER_REGISTER_RESPONSE_EXPECTED in response.text, f'Status is {response.status_code} == 200, text {USER_REGISTER_RESPONSE_EXPECTED} in {response.text}'

    @pytest.mark.parametrize(
        ['user_data','status_code_expected', 'response_text_expected'],
        [
            (USER_REGISTER_DATA, 403, USER_ALREADY_EXISTS),
            (USER_LOGIN_DATA, 403, USER_REGISTER_DATA_WITHOUT_NAME)
        ]
    )
    @allure.title("Проверка статуса и тела ответа с параметром {user_data}")
    def test_create_user_negative(self, user_data, status_code_expected, response_text_expected):
        status_code, response_text = UserMethods().register_user_with_data(user_data)
        assert status_code == status_code_expected and response_text == response_text_expected, f'Status is {status_code} == {status_code_expected}, response body is {response_text} == {response_text_expected}'

@allure.description("Проверка авторизации пользователей")
class TestAuthUser:
    @pytest.mark.parametrize(
        ['user_data','status_code_expected', 'response_text_expected'],
        [
            (USER_LOGIN_DATA, 200, USER_AUTH_RESPONSE_EXPECTED),
            (USER_WRONG_LOGIN_DATA, 401, USER_AUTH_WITH_WRONG_DATA_RESPONSE_EXPECTED),
            (USER_WRONG_PASSWORD_DATA, 401, USER_AUTH_WITH_WRONG_DATA_RESPONSE_EXPECTED)
        ]
    )
    @allure.title("Проверка статуса и тела ответа с параметром {user_data}")
    def test_auth_user(self, user_data, status_code_expected, response_text_expected):
        response = UserMethods().auth_user(user_data)
        assert response.status_code == status_code_expected and response_text_expected in response.text, f'Status is {response.status_code} == {status_code_expected}, part or all of response text is {response_text_expected} in {response.text}'

@allure.description("Проверка изменения данных пользователя")
class TestChangeDataUser:

    @pytest.mark.parametrize(
        'key',
        [
            'email',
            'name'
        ]
    )
    @allure.title("Проверка статуса и тела ответа с параметром {key}")
    def test_change_data_user_with_auth(self, user, key):
        response, token = user
        data_user = response.json()['user']
        data_user[key] = f'2025{data_user[key]}'
        USER_PATCH_DATA["user"] = data_user
        user_patch_data = f'{USER_PATCH_DATA}'
        response_text_expected = user_patch_data.replace(' True', 'true').replace(' ', '').replace("'",'"')
        status_code, response_text = UserMethods().patch_user(data_user, token)
        assert status_code == 200 and response_text == response_text_expected, f"Status is {status_code} == 200, response body is {response_text} == {response_text_expected}"

    @pytest.mark.parametrize(
        'key',
        [
            'email',
            'name'
        ]
    )
    @allure.title("Проверка статуса и тела ответа с параметром {key}")
    def test_change_data_user_without_auth(self, user, key):
        response, _ = user
        data_user = response.json()['user']
        data_user[key] = f'2025{data_user[key]}'
        token = None
        status_code, response_text = UserMethods().patch_user(data_user, token)
        assert status_code == 401 and response_text == RESPONSE_USER_PATCH_DATA_WITHOUT_TOKEN, f'Status is {status_code} == 401, response body is {response_text} == {RESPONSE_USER_PATCH_DATA_WITHOUT_TOKEN}'
