import allure
from urls import Urls

@allure.epic("Веб-приложение Самокат")
@allure.feature("Кликабельные лого в шапке")
class TestBasePage:
    @allure.title('Проверка редиректа на страницу яндекса по клику на лого яндекса')
    def test_click_yandex_logo_redirect(self,base_page):
        base_page.click_yandex_logo()
        assert Urls.YA_URL in base_page.get_redirect_url()

    @allure.title('Проверка редиректа на главную страницу по клику на лого скутера')
    def test_click_scooter_logo_main_page(self,driver,base_page):
        base_page.click_order_button()
        base_page.click_scooter_logo()
        assert driver.current_url == Urls.BASE_URL