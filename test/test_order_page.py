from pages.main_page import MainPageScooter
from pages.header_page import HeaderPageScooter
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest
import allure

@allure.epic("Веб-приложение Самокат")
@allure.feature("Форма оформления заказа")
@allure.story("Создание заказа с разными входными данными")
class TestOrderPage:

    ORDER_DATA = [
        (MainPageScooter.big_order_button,"Иван", "Иванов", "Москва, ул. Ленина 1", "Сокольники", "79991112233"),
        (HeaderPageScooter.order_button,"Пётр", "Петров", "Москва, ул. Мира 10", "Черкизовская", "79994445566")
    ]

    @pytest.mark.parametrize("button_type, name, surname, address, metro, phone", ORDER_DATA)
    def test_valid_order_success(self,driver,order_page,button_type, name, surname, address, metro, phone):
        allure.dynamic.title('Заполнение полей и создание заказа')
        driver.find_element(*button_type).click()
        WebDriverWait(driver, 3).until(EC.presence_of_element_located(order_page.name_input))
        order_page.fill_name_input (name)
        order_page.fill_second_name_input(surname)
        order_page.fill_address_input(address)
        order_page.fill_metro_input(metro)
        order_page.fill_phone_input(phone)
        order_page.click_first_submit()
        WebDriverWait(driver, 3).until(EC.presence_of_element_located(order_page.date_input))
        order_page.fill_date_input()
        order_page.fill_duration_input()
        order_page.fill_color()
        order_page.click_second_submit()
        WebDriverWait(driver, 3).until(EC.element_to_be_clickable(order_page.confirm_button))
        order_page.click_confirm_button()
        WebDriverWait(driver, 3).until(EC.presence_of_element_located(order_page.success_label))
        order_page.click_status_button()
        assert "track" in driver.current_url
       








