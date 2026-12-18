import allure
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Поиск элемента: {locator}")
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Поиск элементов: {locator}")
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step("Клик по элементу: {locator}")
    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step("JS-клик по элементу: {locator}")
    def js_click(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Получение текста элемента: {locator}")
    def get_text(self, locator):
        return self.find_element(locator).text

    @allure.step("Получение текущего URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Проверка видимости элемента: {locator}")
    def is_element_visible(self, locator):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except Exception:
            return False

    @allure.step("Проверка исчезновения элемента: {locator}")
    def is_element_invisible(self, locator):
        try:
            self.wait.until(EC.invisibility_of_element_located(locator))
            return True
        except Exception:
            return False

    @allure.step("Обновление страницы")
    def refresh(self):
        self.driver.refresh()

    @allure.step("Получение имени браузера")
    def get_browser_name(self):
        return self.driver.name

    @allure.step("Перетаскивание элемента {source} в {target}")
    def drag_and_drop(self, source, target):
        source_el = self.find_element(source)
        target_el = self.find_element(target)
        ActionChains(self.driver).drag_and_drop(source_el, target_el).perform()

    @allure.step("Перетаскивание элемента {source} в {target} через JS (Firefox)")
    def drag_and_drop_js(self, source, target):
        source_el = self.find_element(source)
        target_el = self.find_element(target)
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
            source_el,
            target_el,
        )

    @allure.step("Ожидание условия с обновлением страницы")
    def wait_until_with_refresh(self, condition, timeout=20, poll_frequency=3):
        wait = WebDriverWait(self.driver, timeout, poll_frequency=poll_frequency)

        def _predicate(_):
            if condition():
                return True
            self.refresh()
            return False

        try:
            wait.until(_predicate)
            return True
        except Exception:
            return False