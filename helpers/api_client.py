import requests

from urls import API_URL


class ApiClient:
    """Минимальный клиент для создания заказа через API."""

    @staticmethod
    def register(email, password, name):
        return requests.post(
            f"{API_URL}/auth/register",
            json={"email": email, "password": password, "name": name},
        )

    @staticmethod
    def login(email, password):
        return requests.post(
            f"{API_URL}/auth/login",
            json={"email": email, "password": password},
        )

    @staticmethod
    def get_ingredients():
        return requests.get(f"{API_URL}/ingredients")

    @staticmethod
    def create_order(ingredient_ids, access_token):
        return requests.post(
            f"{API_URL}/orders",
            json={"ingredients": ingredient_ids},
            headers={"Authorization": access_token},
        )