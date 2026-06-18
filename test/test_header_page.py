import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

@allure.epic("Веб-приложение Самокат")
@allure.feature("Кликабельные лого в шапке")
class TestHeaderPage:
    @allure.title('Проверка редиректа на страницу яндекса по клику на лого яндекса')
    def test_click_yandex_logo_redirect(self,driver,header_page):
        header_page.click_yandex_logo()
        
        assert "https://ya.ru" in header_page.get_redirect_url()

    @allure.title('Проверка редиректа на главную страницу по клику на лого скутера')
    def test_click_scooter_logo_main_page(self,driver,header_page):
        header_page.click_order_button()
        header_page.click_scooter_logo()
        assert driver.current_url == "https://qa-scooter.education-services.ru/"