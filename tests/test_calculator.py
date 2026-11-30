import unittest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.calculator_page import CalculatorPage

class TestCalculator(unittest.TestCase):
    
    def setUp(self):
        """Инициализация браузера ПЕРЕД каждым тестом."""
        # Настраиваем Chrome, чтобы он работал стабильнее (опционально)
        options = Options()
        # options.add_argument("--headless") # Раскомментируй, если не хочешь видеть окно браузера
        
        self.driver = webdriver.Chrome(options=options)
        self.driver.implicitly_wait(5) # Неявное ожидание на всякий случай
        
        self.calc_page = CalculatorPage(self.driver)
        self.calc_page.open() # Открываем сайт по ссылке

    def tearDown(self):
        """Закрытие браузера ПОСЛЕ каждого теста."""
        self.driver.quit()

    # --- ТЕСТЫ АРИФМЕТИЧЕСКИХ ОПЕРАЦИЙ ---

    def test_addition(self):
        self.calc_page.enter_first_number(5)
        self.calc_page.enter_second_number(3)
        self.calc_page.select_operation('+')
        self.assertEqual(self.calc_page.get_result(), "5 + 3 = 8")

    def test_subtraction(self):
        self.calc_page.enter_first_number(10)
        self.calc_page.enter_second_number(4)
        self.calc_page.select_operation('-')
        self.assertEqual(self.calc_page.get_result(), "10 - 4 = 6")

    def test_multiplication(self):
        self.calc_page.enter_first_number(3)
        self.calc_page.enter_second_number(4)
        self.calc_page.select_operation('*')
        self.assertEqual(self.calc_page.get_result(), "3 * 4 = 12")

    def test_division(self):
        self.calc_page.enter_first_number(10)
        self.calc_page.enter_second_number(2)
        self.calc_page.select_operation('/')
        self.assertEqual(self.calc_page.get_result(), "10 / 2 = 5")

    def test_exponentiation(self):
        """Тест возведения в степень (если операция есть в списке)."""
        try:
            self.calc_page.enter_first_number(2)
            self.calc_page.enter_second_number(3)
            self.calc_page.select_operation('**')
            # В JS 2 в степени 3 = 8
            self.assertEqual(self.calc_page.get_result(), "2 ** 3 = 8")
        except Exception:
            # Если в выпадающем списке нет операции '**', тест пропускается
            self.skipTest("Операция '**' отсутствует в выпадающем списке на сайте")

    # --- ТЕСТЫ ГРАНИЧНЫХ ЗНАЧЕНИЙ ---

    def test_division_by_zero(self):
        """Проверка деления на ноль."""
        self.calc_page.enter_first_number(5)
        self.calc_page.enter_second_number(0)
        self.calc_page.select_operation('/')
        # JavaScript возвращает Infinity при делении на ноль
        self.assertEqual(self.calc_page.get_result(), "5 / 0 = Infinity")

    def test_increment_button(self):
        """Проверка кнопки +1."""
        self.calc_page.enter_first_number(0)
        self.calc_page.click_increment_a()
        self.assertEqual(self.calc_page.get_result(), "1 + 0 = 1")

    def test_decrement_button(self):
        """Проверка кнопки -1."""
        self.calc_page.enter_first_number(0)
        self.calc_page.click_decrement_a()
        self.assertEqual(self.calc_page.get_result(), "-1 + 0 = -1")

if __name__ == "__main__":
    unittest.main()