from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, LoginFormLocators, HeaderLocators

class TestUserLogin:
    def test_user_login(self, driver):
        driver.get("https://qa-desk.education-services.ru/")

        # 1. Нажать кнопку «Вход и регистрация»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.LOGIN_REG_BTN)).click()

        # 2. Заполнить все поля формы авторизации и нажать кнопку «Войти»
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOG_EMAIL_INPUT)).send_keys('sikorskaia34@yandex.com')
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOG_PASSWORD_INPUT)).send_keys('12345678')
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOG_LOGIN_BTN)).click()

        # 3. Проверить: произошёл переход на главную страницу, отображается аватар и имя User
        user_avatar_displayed = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(HeaderLocators.USER_AVATAR)).is_displayed()
        user_name_displayed = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(HeaderLocators.USER_NAME)).text
        assert user_avatar_displayed, 'Аватар пользователя не отображается'
        assert user_name_displayed == 'User.'
    
    def test_user_logout(self, driver):
        driver.get("https://qa-desk.education-services.ru/")

        # 1. Нажать кнопку «Вход и регистрация»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.LOGIN_REG_BTN)).click()

        # 2. Заполнить все поля формы авторизации и нажать кнопку «Войти»
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOG_EMAIL_INPUT)).send_keys('sikorskaia34@yandex.com')
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOG_PASSWORD_INPUT)).send_keys('12345678')
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOG_LOGIN_BTN)).click()

        # 3. Проверить: произошёл переход на главную страницу, отображается аватар 
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(HeaderLocators.USER_AVATAR))

        # 4. Нажать кнопку «Выйти»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(HeaderLocators.LOGOUT_BTN)).click()

        # 5. Проверить: аватар и имя User больше не отображаются, видна кнопка «Вход и регистрация»
        avatar_disappeared = WebDriverWait(driver, 10).until(expected_conditions.invisibility_of_element_located(HeaderLocators.USER_AVATAR))
        name_disappeared = WebDriverWait(driver, 10).until(expected_conditions.invisibility_of_element_located(HeaderLocators.USER_NAME))
        login_btn_displayed = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(MainPageLocators.LOGIN_REG_BTN)).is_displayed()
        assert avatar_disappeared
        assert name_disappeared
        assert login_btn_displayed
