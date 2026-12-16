import allure

from helpers.api_client import ApiClient
from helpers.data_generator import generate_random_email, generate_random_name


@allure.feature("Лента заказов")
class TestOrderFeed:

    @staticmethod
    def _create_order_via_api():
        """Регистрирует пользователя и создаёт заказ через API.

        Возвращает номер заказа (order['number']).
        """
        email = generate_random_email()
        password = "password123"
        name = generate_random_name()

        ApiClient.register(email, password, name)
        login_response = ApiClient.login(email, password)
        token = login_response.json()["accessToken"]

        ingredients_response = ApiClient.get_ingredients()
        ingredient_ids = [
            item["_id"] for item in ingredients_response.json()["data"][:2]
        ]

        order_response = ApiClient.create_order(ingredient_ids, token)
        return order_response.json()["order"]["number"]

    @allure.title("Счётчик «Выполнено за всё время» увеличивается при создании заказа")
    def test_total_orders_counter_increases(self, main_page, order_feed_page):
        main_page.click_order_feed()
        count_before = order_feed_page.get_total_orders_count()

        self._create_order_via_api()

        order_feed_page.refresh()
        count_after = order_feed_page.get_total_orders_count()

        assert count_after > count_before

    @allure.title("Счётчик «Выполнено за сегодня» увеличивается при создании заказа")
    def test_today_orders_counter_increases(self, main_page, order_feed_page):
        main_page.click_order_feed()
        count_before = order_feed_page.get_today_orders_count()

        self._create_order_via_api()

        order_feed_page.refresh()
        count_after = order_feed_page.get_today_orders_count()

        assert count_after > count_before

    @allure.title("Номер заказа появляется в разделе «В работе»")
    def test_order_number_in_progress(self, main_page, order_feed_page):
        order_number = self._create_order_via_api()

        main_page.click_order_feed()

        assert order_feed_page.wait_for_order_in_progress(order_number)