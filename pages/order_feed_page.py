import time

import allure

from pages.base_page import BasePage
from locators.order_feed_page_locators import OrderFeedPageLocators


class OrderFeedPage(BasePage):
    @allure.step("Получение счётчика «Выполнено за всё время»")
    def get_total_orders_count(self):
        return int(self.get_text(OrderFeedPageLocators.TOTAL_ORDERS_COUNTER))

    @allure.step("Получение счётчика «Выполнено за сегодня»")
    def get_today_orders_count(self):
        return int(self.get_text(OrderFeedPageLocators.TODAY_ORDERS_COUNTER))

    @allure.step("Получение списка номеров заказов в работе")
    def get_in_progress_order_numbers(self):
        elements = self.driver.find_elements(
            *OrderFeedPageLocators.IN_PROGRESS_ORDER_NUMBER
        )
        return [el.text.strip() for el in elements if el.text.strip()]

    @allure.step("Проверка, что номер заказа есть в разделе «В работе»")
    def is_order_in_progress(self, order_number):
        numbers = self.get_in_progress_order_numbers()
        return any(str(order_number) in number for number in numbers)

    @allure.step("Ожидание появления номера заказа в разделе «В работе»")
    def wait_for_order_in_progress(self, order_number, timeout=20, poll=3):
        end = time.time() + timeout
        while time.time() < end:
            numbers = self.get_in_progress_order_numbers()
            if any(str(order_number) in number for number in numbers):
                return True
            self.driver.refresh()
            time.sleep(poll)
        return False