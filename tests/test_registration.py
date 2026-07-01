import random
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, RegistrationFormLocators, HeaderLocators

class TestRegistration:
    def test_succesusful_registration(self, driver):
        driver.get("https://qa-desk.education-services.ru/")

        # 1. Нажать кнопку «Вход и регистрация»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.LOGIN_REG_BTN)).click()

        # 2. Нажать кнопку «Нет аккаунта»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.NO_ACCOUNT_BTN)).click()

        # 3. Генерируем уникальный email
        uniq_email = f"user{random.randint(100, 999)}@yandex.com"

        # 4. Заполнить все поля формы регистрации и нажать кнопку «Создать аккаунт»
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.REG_EMAIL_INPUT)).send_keys(uniq_email)
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.REG_PASSWORD_INPUT)).send_keys("Password123")
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.REG_PASSWORD_REPEAT_INPUT)).send_keys("Password123")
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.CREATE_ACCOUNT_BTN)).click()

        # 5. Проверить: произошёл переход на главную страницу, отображается аватар и имя User
        user_avatar_displayed = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(HeaderLocators.USER_AVATAR)).is_displayed()
        user_name_displayed = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(HeaderLocators.USER_NAME)).text
        assert user_avatar_displayed, 'Аватар пользователя не отображается'
        assert user_name_displayed == 'User.'

    def test_registration_with_invalid_email(self, driver):
        driver.get("https://qa-desk.education-services.ru/")
        
        # 1. Нажать кнопку «Вход и регистрация» и «Нет аккаунта»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.LOGIN_REG_BTN)).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.NO_ACCOUNT_BTN)).click()

        # 2. Заполнить все поля, ввести НЕКОРРЕКТНЫЙ email и нажать кнопку «Создать аккаунт»
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.REG_EMAIL_INPUT)).send_keys('invalid_email')
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.REG_PASSWORD_INPUT)).send_keys("Password123")
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.REG_PASSWORD_REPEAT_INPUT)).send_keys("Password123")
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.CREATE_ACCOUNT_BTN)).click()

        # 3. Проверка сообщения об ошибке
        error_text = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.EMAIL_ERROR)).text
        assert error_text == 'Ошибка'

    def test_registration_with_invalid_password(self, driver):
        driver.get("https://qa-desk.education-services.ru/")

        # 1. Нажать кнопку «Вход и регистрация» и «Нет аккаунта»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.LOGIN_REG_BTN)).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.NO_ACCOUNT_BTN)).click()

        # 2. Генерируем уникальный email
        uniq_email = f"user{random.randint(100, 999)}@yandex.com"

        # 3. Заполнить поле email, ввести некорректный пароль и нажать кнопку «Создать аккаунт»
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.REG_EMAIL_INPUT)).send_keys(uniq_email)
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.REG_PASSWORD_INPUT)).send_keys("Password123")
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.REG_PASSWORD_REPEAT_INPUT)).send_keys("Password1")
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.CREATE_ACCOUNT_BTN)).click()

        # 4. Проверка сообщения об ошибке
        error_text = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.PASSWORD_ERROR)).text
        assert error_text == 'Пароли не совпадают'
    
    def test_registration_existing_user(self, driver):
        driver.get("https://qa-desk.education-services.ru/")

        # 1. Нажать кнопку «Вход и регистрация» и «Нет аккаунта»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.LOGIN_REG_BTN)).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.NO_ACCOUNT_BTN)).click()

        # 2. Генерируем уникальный email
        uniq_email = f"user{random.randint(100, 999)}@yandex.com"

        # 3. Заполнить все поля и нажать кнопку «Создать аккаунт»
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.REG_EMAIL_INPUT)).send_keys(uniq_email)
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.REG_PASSWORD_INPUT)).send_keys("Password123")
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.REG_PASSWORD_REPEAT_INPUT)).send_keys("Password123")
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.CREATE_ACCOUNT_BTN)).click()

        # 4. Нажать кнопку «Выход» и повторить регистрацию с тем же email
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(HeaderLocators.LOGOUT_BTN)).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.LOGIN_REG_BTN)).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.NO_ACCOUNT_BTN)).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.REG_EMAIL_INPUT)).send_keys(uniq_email)
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.REG_PASSWORD_INPUT)).send_keys("Password123")
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.REG_PASSWORD_REPEAT_INPUT)).send_keys("Password123")
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.CREATE_ACCOUNT_BTN)).click()

        # 4. Проверка сообщения об ошибке
        error_text = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.EMAIL_ERROR)).text
        assert error_text == 'Ошибка'
