from selenium.webdriver.common.by import By

class MainPageLocators:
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

    big_order_button = [By.XPATH, "//div[./div[text()='Как это работает']]//button[text()='Заказать']"]