from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

@allure.epic("Веб-приложение Самокат")
@allure.feature("Вопросы на главной странице")
class TestMainPage:
    @allure.title('Проверка вопроса 1') 
    def test_first_question(self,driver,main_page):
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(main_page.accordion_heading_0))
        assert main_page.click_question_1() == "Сутки — 400 рублей. Оплата курьеру — наличными или картой."

    @allure.title('Проверка вопроса 2') 
    def test_second_question(self,driver,main_page):
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(main_page.accordion_heading_1))
        assert main_page.click_question_2() == "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим."

    @allure.title('Проверка вопроса 3') 
    def test_third_question(self,driver,main_page):
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(main_page.accordion_heading_2))
        assert main_page.click_question_3() == "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30."

    @allure.title('Проверка вопроса 4') 
    def test_fourth_question(self,driver,main_page):
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(main_page.accordion_heading_3))
        assert main_page.click_question_4() == "Только начиная с завтрашнего дня. Но скоро станем расторопнее."

    @allure.title('Проверка вопроса 5') 
    def test_fifth_question(self,driver,main_page):
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(main_page.accordion_heading_4))
        assert main_page.click_question_5() == "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010."

    @allure.title('Проверка вопроса 6') 
    def test_sixth_question(self,driver,main_page):
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(main_page.accordion_heading_5))
        assert main_page.click_question_6() == "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится."

    @allure.title('Проверка вопроса 7') 
    def test_seventh_question(self,driver,main_page):
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(main_page.accordion_heading_6))
        assert main_page.click_question_7() == "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои."

    @allure.title('Проверка вопроса 8') 
    def test_eighth_question(self,driver,main_page):
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(main_page.accordion_heading_7))
        assert main_page.click_question_8() == "Да, обязательно. Всем самокатов! И Москве, и Московской области."
