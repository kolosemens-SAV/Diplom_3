import allure
from selenium.webdriver.common.action_chains import ActionChains

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    @allure.step("Клик по «Конструктор»")
    def click_constructor(self):
        self.js_click(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Клик по «Лента Заказов»")
    def click_order_feed(self):
        self.js_click(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Клик по ингредиенту")
    def click_ingredient(self):
        self.js_click(MainPageLocators.INGREDIENT_ITEM)

    @allure.step("Проверка видимости модалки ингредиента")
    def is_ingredient_modal_visible(self):
        return self.is_element_visible(MainPageLocators.INGREDIENT_DETAILS_MODAL)

    @allure.step("Проверка исчезновения модалки ингредиента")
    def is_ingredient_modal_invisible(self):
        return self.is_element_invisible(MainPageLocators.INGREDIENT_DETAILS_MODAL)

    @allure.step("Закрытие модалки ингредиента")
    def close_modal(self):
        self.js_click(MainPageLocators.MODAL_CLOSE_BUTTON)

    @allure.step("Получение счётчика первого ингредиента")
    def get_ingredient_counter(self):
        ingredient = self.find_element(MainPageLocators.INGREDIENT_ITEM)
        counter = ingredient.find_element(*MainPageLocators.INGREDIENT_COUNTER)
        return int(counter.text)

    @allure.step("Добавление ингредиента в заказ перетаскиванием")
    def add_ingredient(self):
        source = self.find_element(MainPageLocators.INGREDIENT_ITEM)
        target = self.find_element(MainPageLocators.CONSTRUCTOR_DROP_ZONE)

        if self.driver.name == "firefox":
            # Firefox не доставляет HTML5 drop через ActionChains —
            # эмулируем события drag-and-drop вручную через JS.
            self.driver.execute_script(
                """
                const source = arguments[0];
                const target = arguments[1];
                const dataTransfer = new DataTransfer();

                const dragStart = new DragEvent('dragstart', {bubbles: true, cancelable: true, dataTransfer});
                source.dispatchEvent(dragStart);

                const dragEnter = new DragEvent('dragenter', {bubbles: true, cancelable: true, dataTransfer});
                target.dispatchEvent(dragEnter);

                const dragOver = new DragEvent('dragover', {bubbles: true, cancelable: true, dataTransfer});
                target.dispatchEvent(dragOver);

                const drop = new DragEvent('drop', {bubbles: true, cancelable: true, dataTransfer});
                target.dispatchEvent(drop);

                const dragEnd = new DragEvent('dragend', {bubbles: true, cancelable: true, dataTransfer});
                source.dispatchEvent(dragEnd);
                """,
                source,
                target,
            )
        else:
            ActionChains(self.driver).drag_and_drop(source, target).perform()