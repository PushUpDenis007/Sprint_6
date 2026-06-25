from selenium.webdriver.common.by import By

class OrderPageLocators:
    # локатор поля «заказать»
    name_input = [By.XPATH, "//input[@placeholder='* Имя']"]
    second_name_input = [By.XPATH, "//input[@placeholder='* Фамилия']"]
    address_input = [By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']"]
    metro_input = [By.XPATH, "//input[@placeholder='* Станция метро']"]
    metro_submit_button = [By.XPATH, "//ul[@class='select-search__options']/li[1]/button"]
    phone_input = [By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']"]
    first_submit_button = [By.XPATH, "//button[text()='Далее']"]
    second_submit_button = [By.XPATH, "//div[./button[text()='Назад']]/button[text()='Заказать']"]
    date_input = [By.XPATH, "//input[@placeholder='* Когда привезти самокат']"]
    first_date_button = [By.XPATH, "//div[@class='react-datepicker__day react-datepicker__day--001']"]
    duration_input = [By.XPATH, "//div[text()='* Срок аренды']"]
    duration_day_button = [By.XPATH, "//div[text()='сутки']"]
    black_color_button = [By.XPATH, "//label[@for='black']"]
    confirm_button = [By.XPATH, "//div[contains(@class, 'Order_Modal')]//button[text()='Да']"]
    success_label = [By.XPATH, "//div[text()='Заказ оформлен']"]
    status_button = [By.XPATH, "//button[text()='Посмотреть статус']"]