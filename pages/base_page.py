from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import allure
from locators.base_page_locators import BasePageLocators as base

class BasePageScooter:
    
    def __init__(self, driver):
        self.driver = driver

    # метод получил url редиректа и закрыл вкладку
    @allure.step('Получить урл редиректа и закрыть вкладку')
    def get_redirect_url(self):
        WebDriverWait(self.driver, 3).until(EC.number_of_windows_to_be(2))
        self.driver.switch_to.window(self.driver.window_handles[1])
        WebDriverWait(self.driver, 3).until(lambda driver: driver.current_url != "about:blank")
        new_url = self.driver.current_url
        self.driver.close()
        self.driver.switch_to.window(self.driver.window_handles[0])
        return new_url

    def get_current_url(self):
        return self.driver.current_url
    
    def find_element(self, locator):
        return self.driver.find_element(*locator)
    
    def click_element(self, locator):
        self.find_element(locator).click()

    @allure.step('Принять куки')
    def close_coockie_window(self):
        self.click_element(base.coockie_button)

    @allure.step('Дождать когда элемент станет кликабельным')
    def wait_for_clickable(self,locator):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator))     

    @allure.step('Дождать когда элемент появится на странице')
    def wait_for_located(self,locator):
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(locator))

    @allure.step('Дождать когда элемент станет видимым')
    def wait_for_visibility(self,locator):
        WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located(locator))

    @allure.step('Получить текст')
    def get_text(self,locator):
        return self.find_element(locator).text

    @allure.step('Отправить текст "{text}"')
    def send_keys(self, locator, text):
        self.find_element(locator).send_keys(text)
