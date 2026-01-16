import pytest
import time
from selenium.webdriver.common.by import By

# URL страницы товара для тестирования
PRODUCT_URL = 'https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/'

class TestShoppingCart():
    def test_presence_of_add_to_cart_button(self, browser):
        # Открытие целевой страницы товара
        browser.get(PRODUCT_URL)
        # Пауза для визуальной проверки страницы
        time.sleep(30)

        # Поиск элемента кнопки добавления в корзину
        cart_button = browser.find_element(By.CLASS_NAME, 'btn-add-to-basket')

        # Верификация наличия кнопки на странице
        assert cart_button is not None, "Кнопка добавления в корзину отсутствует"