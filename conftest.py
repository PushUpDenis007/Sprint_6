import pytest
import allure
from selenium import webdriver
from pages.base_page import BasePageScooter
from pages.main_page import MainPageScooter
from pages.order_page import OrderPageScooter
from urls import Urls

@pytest.fixture(scope="class")
def driver():
    with allure.step('Открываем сайт Скутер'):
        driver = webdriver.Firefox()
        driver.get(Urls.BASE_URL)
    yield driver
    with allure.step('Закрываем сайт Скутер'):
        driver.quit()

@allure.title('Принять куки')
@pytest.fixture(autouse=True)
def accept_cookies(driver):
    base_page = BasePageScooter(driver)
    try:
        base_page.close_coockie_window()
    except Exception:
        pass

@pytest.fixture
def main_page(driver):
    #page = MainPageScooter(driver)
    #page.close_coockie_window()
    return MainPageScooter(driver)

@pytest.fixture
def order_page(driver):
    return OrderPageScooter(driver)

@pytest.fixture
def base_page(driver):
    return BasePageScooter(driver)