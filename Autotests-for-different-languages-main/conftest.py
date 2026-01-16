import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def pytest_addoption(parser):
    # Регистрируем опцию для выбора языка интерфейса
    parser.addoption('--language',
                     action='store',
                     default='ru',
                     help="Выбор языка интерфейса браузера")

@pytest.fixture(scope="function")
def browser(request):
    # Извлекаем значение языка из параметров запуска
    lang = request.config.getoption('language')

    # Конфигурируем опции Chrome
    chrome_options = Options()
    # Устанавливаем предпочтительный язык для браузера
    chrome_options.add_experimental_option('prefs', {'intl.accept_languages': lang})

    # Создаем экземпляр драйвера браузера
    driver = webdriver.Chrome(options=chrome_options)
    # Устанавливаем неявное ожидание для элементов
    driver.implicitly_wait(5)

    # Возвращаем браузер для использования в тесте
    yield driver

    # Завершаем работу браузера после теста
    driver.quit()