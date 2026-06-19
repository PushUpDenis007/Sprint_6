from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure
from locators.main_page_locators import MainPageLocators as main
from pages.base_page import BasePageScooter

class MainPageScooter(BasePageScooter):

    @allure.step('Нажать на кнопку заказа в теле страницы')
    def click_big_order_button (self):
        self.driver.find_element(*main.big_order_button).click()
    
    @allure.step('Нажать на Вопрос 1')
    def click_question (self,qlocator,alocator):
        self.driver.find_element(*qlocator).click()
        WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located((alocator)))
        return self.driver.find_element(*alocator).text