import allure
from locators.main_page_locators import MainPageLocators as main
from pages.base_page import BasePageScooter
from locators.base_page_locators import BasePageLocators

class MainPageScooter(BasePageScooter):

    @allure.step('Нажать на кнопку заказа в теле страницы')
    def click_big_order_button (self):
        self.click_element(main.big_order_button)
    
    @allure.step('Нажать на Вопрос')
    def click_question (self,qlocator,alocator):
        self.click_element(qlocator)
        self.wait_for_visibility(alocator)
        return self.get_text(alocator)
    
    @allure.step('Нажать на лого Яндекса')
    def click_yandex_logo(self):
        self.click_element(BasePageLocators.yandex_button)
    
    @allure.step('Нажать на лого Скутера')
    def click_scooter_logo(self):
        self.click_element(BasePageLocators.scooter_button)

    @allure.step('Нажать на кнопку заказа в шапке')
    def click_order_button(self):
        self.click_element(BasePageLocators.order_button)