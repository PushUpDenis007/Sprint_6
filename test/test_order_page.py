import pytest
import allure
from data import OrderPageParams as order
from locators.order_page_locators import OrderPageLocators as order_locators

@allure.epic("Веб-приложение Самокат")
@allure.feature("Форма оформления заказа")
class TestOrderPage:

    @pytest.mark.parametrize("button_type, name, surname, address, metro, phone", order.ORDER_DATA)
    def test_valid_order_success(self,driver,order_page,button_type, name, surname, address, metro, phone):
        allure.dynamic.title('Заполнение полей и создание заказа')
        driver.find_element(*button_type).click()
        order_page.wait_for_located(order_locators.name_input)
        order_page.fill_name_input (name)
        order_page.fill_second_name_input(surname)
        order_page.fill_address_input(address)
        order_page.fill_metro_input(metro)
        order_page.fill_phone_input(phone)
        order_page.click_first_submit()
        order_page.wait_for_located(order_locators.date_input)
        order_page.fill_date_input()
        order_page.fill_duration_input()
        order_page.fill_color()
        order_page.click_second_submit()
        order_page.wait_for_clickable(order_locators.confirm_button)
        order_page.click_confirm_button()
        order_page.wait_for_located(order_locators.success_label)
        order_page.click_status_button()
        assert "track" in driver.current_url
       








