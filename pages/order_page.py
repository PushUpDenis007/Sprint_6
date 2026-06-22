import allure
from locators.order_page_locators import OrderPageLocators as order
from pages.base_page import BasePageScooter

class OrderPageScooter(BasePageScooter):

    @allure.step('Заполнить поле Имя')
    def fill_name_input (self, name):
        self.send_keys(order.name_input, name)

    @allure.step('Заполнить поле Фамилия')
    def fill_second_name_input (self, name):
        self.send_keys(order.second_name_input, name)

    @allure.step('Заполнить поле Адрес')
    def fill_address_input (self,address):
        self.send_keys(order.address_input, address)

    @allure.step('Заполнить поле Метро')
    def fill_metro_input(self, metro = None):
        if metro is None:
            metro = "Бульвар Рокоссовского"
        self.send_keys(order.metro_input, metro)
        self.wait_for_located (order.metro_submit_button)
        self.click_element(order.metro_submit_button)
    
    @allure.step('Заполнить поле Номер')
    def fill_phone_input (self,phone):
        self.send_keys(order.phone_input, phone)

    @allure.step('Подтвердить первую форму')
    def click_first_submit(self):
        self.click_element(order.first_submit_button)
        self.wait_for_located(order.date_input)

    @allure.step('Заполнить поле Дата')
    def fill_date_input(self):
        self.click_element(order.date_input)
        self.click_element(order.first_date_button)

    @allure.step('Заполнить длительность')
    def fill_duration_input(self):
        self.click_element(order.duration_input)
        self.click_element(order.duration_day_button)

    @allure.step('Заполнить поле Цвет')
    def fill_color(self):
        self.click_element(order.black_color_button)
    
    @allure.step('Подтвердить вторую форму')
    def click_second_submit(self):
        self.click_element(order.second_submit_button)

    @allure.step('Подтвердить заказ')
    def click_confirm_button(self):
        self.click_element(order.confirm_button)

    @allure.step('Нажать на кнопку Статус заказа')
    def click_status_button(self):
        self.click_element(order.status_button)
