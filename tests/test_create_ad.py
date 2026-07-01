from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, LoginFormLocators, HeaderLocators, AdFormLocators

class TestCreateAd:
    def test_create_ad_unauthorized_user(self, driver):
        driver.get("https://qa-desk.education-services.ru/")

        # 1. Нажать кнопку «Разместить объявление»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.CREATE_ADVERT_BTN)).click()

        # 2. Проверить: отображается модальное окно с заголовком «Чтобы разместить объявление, авторизуйтесь»
        auth_alert_text = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(AdFormLocators.AUTH_ALERT_HEADER)).text
        assert auth_alert_text == "Чтобы разместить объявление, авторизуйтесь"

    def test_create_ad_authorized_use(self, driver):
        driver.get("https://qa-desk.education-services.ru/")

        # 1. Нажать кнопку «Вход и регистрация»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.LOGIN_REG_BTN)).click()

        # 2. Заполнить все поля формы авторизации и нажать кнопку «Войти»
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOG_EMAIL_INPUT)).send_keys('sikorskaia34@yandex.com')
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOG_PASSWORD_INPUT)).send_keys('12345678')
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOG_LOGIN_BTN)).click()

        # 3. Проверить: произошёл переход на главную страницу, отображается аватар и имя User
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(HeaderLocators.USER_AVATAR))

        # 4. Нажать кнопку «Разместить объявление»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.CREATE_ADVERT_BTN)).click()

        # 5. Заполнить все поля формы
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(AdFormLocators.TITLE_CONTAINER)).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdFormLocators.TITLE_INPUT)).send_keys('Портрет Дориана Грея')
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(AdFormLocators.DESCRIPTION_CONTAINER)).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdFormLocators.DESCRIPTION_INPUT)).send_keys('Книга Оскара Уайлда Портрет Дориана Грея')
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(AdFormLocators.PRICE_CONTAINER)).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdFormLocators.PRICE_INPUT)).send_keys('300')

        # 6. Выбрать из Dropdown «Категорию» и «Город»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdFormLocators.CATEGORY_DROPDOWN)).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdFormLocators.CATEGORY_OPTION)).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdFormLocators.CITY_DROPDOWN)).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdFormLocators.CITY_OPTION)).click()

        # 7. Выбрать RadioButton «Состояние товара»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdFormLocators.CONDITION_RADIO)).click()

        # 8. Нажать кнопку «Опубликовать»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdFormLocators.PUBLISH_BTN)).click()
        WebDriverWait(driver, 10).until(expected_conditions.invisibility_of_element_located(AdFormLocators.TITLE_INPUT))
        
        # 9. Перейти в профиль пользователя и проверить: в блоке «Мои объявления» отображается созданное объявление
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(HeaderLocators.USER_AVATAR)).click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(HeaderLocators.MY_PROFILE_PAGE))
        my_ads_displayed = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(AdFormLocators.MY_ADS_BLOCK))
        assert my_ads_displayed.is_displayed()