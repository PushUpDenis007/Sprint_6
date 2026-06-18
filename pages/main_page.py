from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure


class MainPageScooter:
    # локатор кнопки вопросов
    accordion_heading_0 = [By.ID, 'accordion__heading-0']
    acoordion_heading_0_answer = [By.XPATH, "//div[@id='accordion__panel-0']/p"]
    accordion_heading_1 = [By.ID, 'accordion__heading-1']
    acoordion_heading_1_answer = [By.XPATH, "//div[@id='accordion__panel-1']/p"]
    accordion_heading_2 = [By.ID, 'accordion__heading-2']
    acoordion_heading_2_answer = [By.XPATH, "//div[@id='accordion__panel-2']/p"]
    accordion_heading_3 = [By.ID, 'accordion__heading-3']
    acoordion_heading_3_answer = [By.XPATH, "//div[@id='accordion__panel-3']/p"]
    accordion_heading_4 = [By.ID, 'accordion__heading-4']
    acoordion_heading_4_answer = [By.XPATH, "//div[@id='accordion__panel-4']/p"]
    accordion_heading_5 = [By.ID, 'accordion__heading-5']
    acoordion_heading_5_answer = [By.XPATH, "//div[@id='accordion__panel-5']/p"]
    accordion_heading_6 = [By.ID, 'accordion__heading-6']
    acoordion_heading_6_answer = [By.XPATH, "//div[@id='accordion__panel-6']/p"]
    accordion_heading_7 = [By.ID, 'accordion__heading-7']
    acoordion_heading_7_answer = [By.XPATH, "//div[@id='accordion__panel-7']/p"]
   
    # локатор поля «заказать»
    big_order_button = [By.XPATH, "//div[./div[text()='Как это работает']]//button[text()='Заказать']"]
    
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Нажать на кнопку заказа в теле страницы')
    def click_big_order_button (self):
        self.driver.find_element(*self.big_order_button).click()
    
    @allure.step('Нажать на Вопрос 1')
    def click_question_1 (self):
        self.driver.find_element(*self.accordion_heading_0).click()
        WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located(self.acoordion_heading_0_answer))
        return self.driver.find_element(*self.acoordion_heading_0_answer).text

    @allure.step('Нажать на Вопрос 2')
    def click_question_2 (self):
        self.driver.find_element(*self.accordion_heading_1).click()
        WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located(self.acoordion_heading_1_answer))
        return self.driver.find_element(*self.acoordion_heading_1_answer).text
    
    @allure.step('Нажать на Вопрос 3')
    def click_question_3 (self):
        self.driver.find_element(*self.accordion_heading_2).click()
        WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located(self.acoordion_heading_2_answer))
        return self.driver.find_element(*self.acoordion_heading_2_answer).text

    @allure.step('Нажать на Вопрос 4')
    def click_question_4 (self):
        self.driver.find_element(*self.accordion_heading_3).click()
        WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located(self.acoordion_heading_3_answer))
        return self.driver.find_element(*self.acoordion_heading_3_answer).text
    
    @allure.step('Нажать на Вопрос 5')
    def click_question_5 (self):
        self.driver.find_element(*self.accordion_heading_4).click()
        WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located(self.acoordion_heading_4_answer))
        return self.driver.find_element(*self.acoordion_heading_4_answer).text
    
    @allure.step('Нажать на Вопрос 6')
    def click_question_6 (self):
        self.driver.find_element(*self.accordion_heading_5).click()
        WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located(self.acoordion_heading_5_answer))
        return self.driver.find_element(*self.acoordion_heading_5_answer).text
    
    @allure.step('Нажать на Вопрос 7')
    def click_question_7 (self):
        self.driver.find_element(*self.accordion_heading_6).click()
        WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located(self.acoordion_heading_6_answer))
        return self.driver.find_element(*self.acoordion_heading_6_answer).text
    
    @allure.step('Нажать на Вопрос 8')
    def click_question_8 (self):
        self.driver.find_element(*self.accordion_heading_7).click()
        WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located(self.acoordion_heading_7_answer))
        return self.driver.find_element(*self.acoordion_heading_7_answer).text
