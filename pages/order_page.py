from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import allure

class OrderPageScooter:
    # локатор поля «заказать»
    name_input = [By.XPATH, "//input[@placeholder='* Имя']"]
    second_name_input = [By.XPATH, "//input[@placeholder='* Фамилия']"]
    address_input = [By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']"]
    metro_input = [By.XPATH, "//input[@placeholder='* Станция метро']"]
    metro_submit_button = [By.XPATH, "//ul[@class='select-search__options']/li[1]/button"]
    phone_input = [By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']"]
    first_submit_button = [By.XPATH, "//button[text()='Далее']"]
    second_submit_button = [By.XPATH, "//div[./button[text()='Назад']]/button[text()='Заказать']"]
    date_input = [By.XPATH, "//input[@placeholder='* Когда привезти самокат']"]
    first_date_button = [By.XPATH, "//div[@class='react-datepicker__day react-datepicker__day--001']"]
    duration_input = [By.XPATH, "//div[text()='* Срок аренды']"]
    duration_day_button = [By.XPATH, "//div[text()='сутки']"]
    black_color_button = [By.XPATH, "//label[@for='black']"]
    confirm_button = [By.XPATH, "//div[contains(@class, 'Order_Modal')]//button[text()='Да']"]
    success_label = [By.XPATH, "//div[text()='Заказ оформлен']"]
    status_button = [By.XPATH, "//button[text()='Посмотреть статус']"]

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Заполнить поле Имя')
    def fill_name_input (self, name):
        self.driver.find_element(*self.name_input).send_keys(name)

    @allure.step('Заполнить поле Фамилия')
    def fill_second_name_input (self, name):
        self.driver.find_element(*self.second_name_input).send_keys(name)

    @allure.step('Заполнить поле Адрес')
    def fill_address_input (self,address):
        self.driver.find_element(*self.address_input).send_keys(address)

    @allure.step('Заполнить поле Метро')
    def fill_metro_input(self, metro = None):
        if metro is None:
            metro = "Бульвар Рокоссовского"
        self.driver.find_element(*self.metro_input).send_keys(metro)
        WebDriverWait(self.driver, 3).until(expected_conditions.presence_of_element_located(self.metro_submit_button))
        self.driver.find_element(*self.metro_submit_button).click()
    
    @allure.step('Заполнить поле Номер')
    def fill_phone_input (self,phone):
        self.driver.find_element(*self.phone_input).send_keys(phone)

    @allure.step('Подтвердить первую форму')
    def click_first_submit(self):
        self.driver.find_element(*self.first_submit_button).click()
        WebDriverWait(self.driver, 3).until(expected_conditions.presence_of_element_located(self.date_input))

    @allure.step('Заполнить поле Дата')
    def fill_date_input(self):
        self.driver.find_element(*self.date_input).click()
        self.driver.find_element(*self.first_date_button).click()

    @allure.step('Заполнить длительность')
    def fill_duration_input(self):
        self.driver.find_element(*self.duration_input).click()
        self.driver.find_element(*self.duration_day_button).click()

    @allure.step('Заполнить поле Цвет')
    def fill_color(self):
        self.driver.find_element(*self.black_color_button).click()
    
    @allure.step('Подтвердить вторую форму')
    def click_second_submit(self):
        self.driver.find_element(*self.second_submit_button).click()

    @allure.step('Подтвердить заказ')
    def click_confirm_button(self):
        self.driver.find_element(*self.confirm_button).click()

    @allure.step('Нажать на кнопку Статус заказа')
    def click_status_button(self):
        self.driver.find_element(*self.status_button).click()
