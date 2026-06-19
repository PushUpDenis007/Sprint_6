import allure
from data import MainPageAnswers as main
from locators.main_page_locators import MainPageLocators as main_locators
import pytest

@allure.epic("Веб-приложение Самокат")
@allure.feature("Вопросы на главной странице")
class TestMainPage:
        
    QUESTIONS_DATA = [ 
        (main_locators.accordion_heading_0, main_locators.acoordion_heading_0_answer, main.Q_1_ANSWER),
        (main_locators.accordion_heading_1, main_locators.acoordion_heading_1_answer, main.Q_2_ANSWER),
        (main_locators.accordion_heading_2, main_locators.acoordion_heading_2_answer, main.Q_3_ANSWER),
        (main_locators.accordion_heading_3, main_locators.acoordion_heading_3_answer, main.Q_4_ANSWER),
        (main_locators.accordion_heading_4, main_locators.acoordion_heading_4_answer, main.Q_5_ANSWER),
        (main_locators.accordion_heading_5, main_locators.acoordion_heading_5_answer, main.Q_6_ANSWER),
        (main_locators.accordion_heading_6, main_locators.acoordion_heading_6_answer, main.Q_7_ANSWER),
        (main_locators.accordion_heading_7, main_locators.acoordion_heading_7_answer, main.Q_8_ANSWER),
    ]

    @allure.title('Проверка вопроса 1') 
    @pytest.mark.parametrize("question_locator, answer_locator, expected_answer",QUESTIONS_DATA)
    def test_question(self,main_page, question_locator, answer_locator, expected_answer):
        main_page.wait_for_clickable(question_locator)
        assert main_page.click_question(question_locator,answer_locator) == expected_answer