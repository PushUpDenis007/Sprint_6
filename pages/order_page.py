from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import allure
from locators.order_page_locators import OrderPageLocators as order
from pages.base_page import BasePageScooter

class OrderPageScooter(BasePageScooter):

    @allure.step('Заполнить поле Имя')
    def fill_name_input (self, name):
        self.driver.find_element(*order.name_input).send_keys(name)

    @allure.step('Заполнить поле Фамилия')
    def fill_second_name_input (self, name):
        self.driver.find_element(*order.second_name_input).send_keys(name)

    @allure.step('Заполнить поле Адрес')
    def fill_address_input (self,address):
        self.driver.find_element(*order.address_input).send_keys(address)

    @allure.step('Заполнить поле Метро')
    def fill_metro_input(self, metro = None):
        if metro is None:
            metro = "Бульвар Рокоссовского"
        self.driver.find_element(*order.metro_input).send_keys(metro)
        WebDriverWait(self.driver, 3).until(EC.presence_of_element_located(order.metro_submit_button))
        self.driver.find_element(*order.metro_submit_button).click()
    
    @allure.step('Заполнить поле Номер')
    def fill_phone_input (self,phone):
        self.driver.find_element(*order.phone_input).send_keys(phone)

    @allure.step('Подтвердить первую форму')
    def click_first_submit(self):
        self.driver.find_element(*order.first_submit_button).click()
        WebDriverWait(self.driver, 3).until(EC.presence_of_element_located(order.date_input))

    @allure.step('Заполнить поле Дата')
    def fill_date_input(self):
        self.driver.find_element(*order.date_input).click()
        self.driver.find_element(*order.first_date_button).click()

    @allure.step('Заполнить длительность')
    def fill_duration_input(self):
        self.driver.find_element(*order.duration_input).click()
        self.driver.find_element(*order.duration_day_button).click()

    @allure.step('Заполнить поле Цвет')
    def fill_color(self):
        self.driver.find_element(*order.black_color_button).click()
    
    @allure.step('Подтвердить вторую форму')
    def click_second_submit(self):
        self.driver.find_element(*order.second_submit_button).click()

    @allure.step('Подтвердить заказ')
    def click_confirm_button(self):
        self.driver.find_element(*order.confirm_button).click()

    @allure.step('Нажать на кнопку Статус заказа')
    def click_status_button(self):
        self.driver.find_element(*order.status_button).click()
