import pytest
import allure
from selenium import webdriver
from pages.header_page import HeaderPageScooter
from pages.main_page import MainPageScooter
from pages.order_page import OrderPageScooter


@pytest.fixture(scope="class")
def driver():
    with allure.step('Открываем сайт Скутер'):
        driver = webdriver.Firefox()
        driver.get('https://qa-scooter.education-services.ru')
    yield driver
    with allure.step('Закрываем сайт Скутер'):
        driver.quit()

@allure.title('Принять куки')
@pytest.fixture(autouse=True)
def accept_cookies(driver):
    main_page = HeaderPageScooter(driver)
    try:
        main_page.close_coockie_window()
    except Exception:
        pass

@pytest.fixture
def main_page(driver):
    return MainPageScooter(driver)

@pytest.fixture
def order_page(driver):
    return OrderPageScooter(driver)

@pytest.fixture
def header_page(driver):
    return HeaderPageScooter(driver)