import allure
import pytest
from api_testing.methods.order_methods import OrderMethods
from api_testing.data import ORDER_CREATE_DATA, RESPONSE_ORDER_CREATE_DATA_WITHOUT_AUTH, \
    RESPONSE_ORDER_CREATE_DATA_WITH_AUTH, \
    RESPONSE_ORDER_CREATE_DATA_WITHOUT_INGREDIENTS, ORDER_CREATE_DATA_WRONG_INGREDIENTS, \
    RESPONSE_ORDER_CREATE_DATA_WRONG_INGREDIENTS, RESPONSE_GET_ORDER_WITH_AUTH, ORDER_CREATE_DATA_WITHOUT_INGREDIENTS

@allure.description("Создание заказа")
class TestCreateOrder:
    @pytest.mark.parametrize(
        ['order_data', 'status_code_expected', 'response_text_expected'],
        [
            (ORDER_CREATE_DATA, 200, RESPONSE_ORDER_CREATE_DATA_WITH_AUTH),
            (ORDER_CREATE_DATA_WITHOUT_INGREDIENTS, 400, RESPONSE_ORDER_CREATE_DATA_WITHOUT_INGREDIENTS),
            (ORDER_CREATE_DATA_WRONG_INGREDIENTS, 500, RESPONSE_ORDER_CREATE_DATA_WRONG_INGREDIENTS)
        ]
    )
    @allure.title("Создание заказа с параметром {order_data}")
    def test_create_order(self, order_data, status_code_expected, response_text_expected, take_access_token):
        token = take_access_token
        status_code, response_text = OrderMethods().create_order(order_data, token)
        assert status_code == status_code_expected and response_text_expected in response_text, f'Status is {status_code} == {status_code_expected}, {response_text_expected} in {response_text}'

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self):
        status_code, response_text = OrderMethods().create_order(ORDER_CREATE_DATA, None)
        assert status_code == 200 and RESPONSE_ORDER_CREATE_DATA_WITHOUT_AUTH in response_text, f'Status is {status_code} == 200, {RESPONSE_ORDER_CREATE_DATA_WITHOUT_AUTH} in {response_text}'

@allure.description("Получение заказов пользовaтеля")
class TestGetOrders:

    @pytest.mark.parametrize(
        'response_text_expected',
        [
            RESPONSE_GET_ORDER_WITH_AUTH,
            RESPONSE_ORDER_CREATE_DATA_WITHOUT_AUTH
        ]
    )
    @allure.title("Получение заказов с параметром {response_text_expected}")
    def test_get_orders(self, response_text_expected, take_access_token):
        if response_text_expected == RESPONSE_GET_ORDER_WITH_AUTH:
            status_code, response_text = OrderMethods().get_orders(take_access_token)
        else:
            status_code, response_text = OrderMethods().get_orders
        assert status_code == 200 and response_text_expected in response_text, f'Status is {status_code} == 200, {response_text_expected} in {response_text}'
