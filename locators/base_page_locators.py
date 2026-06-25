from selenium.webdriver.common.by import By

class BasePageLocators:
    order_button = [By.XPATH, "//div[./button[text()='Статус заказа']]/button[text()='Заказать']"]
    scooter_button = [By.XPATH, "//*[contains(@class, 'LogoScooter')]"]
    yandex_button = [By.XPATH, "//*[contains(@class, 'LogoYandex')]"]
    coockie_button = [By.XPATH, "//button[text()= 'да все привыкли']"]
