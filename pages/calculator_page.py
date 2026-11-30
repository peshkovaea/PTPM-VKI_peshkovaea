from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CalculatorPage:
    """Page Object для сайта Simple Calculator (globalsqa)."""

    def __init__(self, driver):
        self.driver = driver
        # Базовый URL сайта
        self.url = "https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/"
        
        # Приватные локаторы (кортежи By)
        self._input_a = (By.CSS_SELECTOR, "input[ng-model='a']")
        self._input_b = (By.CSS_SELECTOR, "input[ng-model='b']")
        self._select_operation = (By.CSS_SELECTOR, "select[ng-model='operation']")
        self._result_text = (By.CSS_SELECTOR, "b.result")
        
        # Кнопки изменения значения
        self._btn_inc_a = (By.CSS_SELECTOR, "button[ng-click='inca()']")
        self._btn_dec_a = (By.CSS_SELECTOR, "button[ng-click='deca()']")

    def open(self):
        """Открывает страницу калькулятора в браузере."""
        self.driver.get(self.url)
        # Ждем до 10 секунд, пока загрузится поле ввода "a"
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self._input_a)
        )

    def enter_first_number(self, number):
        """Вводит число в первое поле (a)."""
        element = self.driver.find_element(*self._input_a)
        element.clear()
        element.send_keys(str(number))

    def enter_second_number(self, number):
        """Вводит число во второе поле (b)."""
        element = self.driver.find_element(*self._input_b)
        element.clear()
        element.send_keys(str(number))

    def select_operation(self, operation):
        """Выбирает арифметическую операцию из выпадающего списка."""
        select_element = Select(self.driver.find_element(*self._select_operation))
        select_element.select_by_value(operation)

    def get_result(self):
        """Возвращает текст с результатом вычисления."""
        # Ждем, пока текст результата обновится
        WebDriverWait(self.driver, 5).until(
            EC.text_to_be_present_in_element(self._result_text, "=")
        )
        return self.driver.find_element(*self._result_text).text

    def click_increment_a(self):
        """Нажимает кнопку +1 для первого числа."""
        self.driver.find_element(*self._btn_inc_a).click()

    def click_decrement_a(self):
        """Нажимает кнопку -1 для первого числа."""
        self.driver.find_element(*self._btn_dec_a).click()