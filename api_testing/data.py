BASE_URL = 'https://stellarburgers.nomoreparties.site/api/'
REGISTER_URL = 'auth/register'
AUTH_URL = 'auth/login'
DELETE_PATCH_USER_URL = 'auth/user'
INGREDIENTS_URL = 'ingredients'
ORDERS_URL = 'orders'

# возможно не используется
USER_REGISTER_DATA = {
"email": "test-1221@yandex.ru",
"password": "Logovo",
"name": "Moh-Natogo"
}

USER_LOGIN_DATA = {
"email": "test-1221@yandex.ru",
"password": "Logovo"
}

USER_WRONG_LOGIN_DATA = {
"email": "1221test-1221@yandex.ru",
"password": "Logovo"
}
USER_WRONG_PASSWORD_DATA = {
"email": "test-1221@yandex.ru",
"password": "Logovo09"
}
#200
USER_REGISTER_RESPONSE_EXPECTED = '"success":true'
USER_AUTH_RESPONSE_EXPECTED = '"success":true'
#403
USER_ALREADY_EXISTS = '{"success":false,"message":"User already exists"}'
#403
USER_REGISTER_DATA_WITHOUT_NAME = '{"success":false,"message":"Email, password and name are required fields"}'
#401
USER_AUTH_WITH_WRONG_DATA_RESPONSE_EXPECTED = '{"success":false,"message":"email or password are incorrect"}'
#200
USER_PATCH_DATA = {"success":True,"user": {"email":"","name":""}}
#401
RESPONSE_USER_PATCH_DATA_WITHOUT_TOKEN = '{"success":false,"message":"You should be authorised"}'

ORDER_CREATE_DATA = {
"ingredients": ["61c0c5a71d1f82001bdaaa6f", "61c0c5a71d1f82001bdaaa6d"]
}

ORDER_CREATE_DATA_WITHOUT_INGREDIENTS = {
"ingredients": []
}

ORDER_CREATE_DATA_WRONG_INGREDIENTS = {
"ingredients": ["61c0c5a71d1f82001bdaaa6", "61c0c5a71d1f82001bdaaad"]
}

RESPONSE_ORDER_CREATE_DATA_WITHOUT_AUTH = '"success":true'
RESPONSE_ORDER_CREATE_DATA_WITH_AUTH = "owner"

# 400
RESPONSE_ORDER_CREATE_DATA_WITHOUT_INGREDIENTS = '{"success":false,"message":"Ingredient ids must be provided"}'
# 500
RESPONSE_ORDER_CREATE_DATA_WRONG_INGREDIENTS = 'Internal Server Error'

# 401
RESPONSE_GET_ORDER_WITHOUT_AUTH = {
"success": False,
"message": "You should be authorised"
}

# 200
RESPONSE_GET_ORDER_WITH_AUTH = '"success":true'
