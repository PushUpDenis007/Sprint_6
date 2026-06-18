from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import allure

class HeaderPageScooter:
    # локатор поля «заказать»
    order_button = [By.XPATH, "//div[./button[text()='Статус заказа']]/button[text()='Заказать']"]
    scooter_button = [By.XPATH, "//*[contains(@class, 'LogoScooter')]"]
    yandex_button = [By.XPATH, "//*[contains(@class, 'LogoYandex')]"]
    coockie_button = [By.XPATH, "//button[text()= 'да все привыкли']"]

    def __init__(self, driver):
        self.driver = driver

    # метод получил url редиректа и закрыл вкладку
    @allure.step('Получить урл редиректа и закрыть вкладку')
    def get_redirect_url(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.number_of_windows_to_be(2))
        self.driver.switch_to.window(self.driver.window_handles[1])
        WebDriverWait(self.driver, 3).until(lambda driver: driver.current_url != "about:blank")
        new_url = self.driver.current_url
        self.driver.close()
        self.driver.switch_to.window(self.driver.window_handles[0])
        return new_url

    @allure.step('Нажать на лого Яндекса')
    def click_yandex_logo(self):
        self.driver.find_element(*self.yandex_button).click()
    
    @allure.step('Нажать на лого Скутера')
    def click_scooter_logo(self):
        self.driver.find_element(*self.scooter_button).click()

    @allure.step('Нажать на кнопку заказа в шапке')
    def click_order_button(self):
        self.driver.find_element(*self.order_button).click()

    @allure.step('Принять куки')
    def close_coockie_window(self):
        self.driver.find_element(*self.coockie_button).click()
