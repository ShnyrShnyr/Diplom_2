import allure
import string
import random
import requests
from api_testing.data import BASE_URL, REGISTER_URL, AUTH_URL, DELETE_PATCH_USER_URL

class UserMethods:
# метод создания нового пользователя возвращает список из логина и пароля
    # если регистрация не удалась, возвращает пустой список
    @allure.step("Метод регистрации нового пользователя возвращает login_pass, payload, response")
    def register_new_user_and_return_login_password(self):
        # метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
        def generate_random_string(length):
            letters = string.ascii_lowercase
            random_string = ''.join(random.choice(letters) for _ in range(length))
            return random_string

        # создаём список, чтобы метод мог его вернуть
        login_pass = []

        # генерируем логин, пароль и имя курьера
        email = f'{generate_random_string(10)}@ya.ru'
        password = generate_random_string(8)
        name = generate_random_string(10)

        # собираем тело запроса
        payload = {
            "email": email,
            "password": password,
            "name": name
        }

        # отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response
        response = requests.post(BASE_URL + REGISTER_URL, data=payload)

        # если регистрация прошла успешно (код ответа 200), добавляем в список логин, пароль и имя пользователя
        if response.status_code == 200:
            login_pass.append(email)
            login_pass.append(password)
            login_pass.append(name)

        # возвращаем список, словарь и response
        return login_pass, payload, response

    @staticmethod
    @allure.step("Создание пользователя с заранее подготовленными данными")
    def register_user_with_data(payload):
        response = requests.post(BASE_URL + REGISTER_URL, data=payload)
        return response.status_code, response.text

    @staticmethod
    @allure.step("Авторизация пользователя")
    def auth_user(payload):
        response = requests.post(BASE_URL + AUTH_URL, data=payload)
        return response

    @staticmethod
    @allure.step("Изменение данных пользователя")
    def patch_user(payload, token:None):
        response = requests.patch(BASE_URL + DELETE_PATCH_USER_URL, data=payload, headers=token)
        return response.status_code, response.text

    @staticmethod
    @allure.step("Изменение данных пользователя")
    def delete_user(token):
        response = requests.delete(BASE_URL + DELETE_PATCH_USER_URL, headers=token)
        return response.status_code, response.text
