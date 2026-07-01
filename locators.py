from selenium.webdriver.common.by import By

class MainPageLocators:
    LOGIN_REG_BTN = (By.XPATH, "//button[text() = 'Вход и регистрация']")
    CREATE_ADVERT_BTN = (By.XPATH, "//button[text() = 'Разместить объявление']")
    NO_ACCOUNT_BTN = (By.XPATH, "//button[text() = 'Нет аккаунта']")

class RegistrationFormLocators:
    REG_EMAIL_INPUT = (By.XPATH, "//input[@name = 'email' and @placeholder = 'Введите Email']")
    REG_PASSWORD_INPUT = (By.XPATH, "//input[@name = 'password' and @placeholder = 'Пароль']")
    REG_PASSWORD_REPEAT_INPUT = (By.XPATH, "//input[@name = 'submitPassword' and @placeholder = 'Повторите пароль']")
    CREATE_ACCOUNT_BTN = (By.XPATH, "//button[text() = 'Создать аккаунт']")
    EXIST_ACCOUNT_BTN = (By.XPATH, "//button[text() = 'Уже есть аккаунт']")
    EMAIL_ERROR = (By.XPATH, "//span[text() = 'Ошибка']")
    PASSWORD_ERROR = (By.XPATH, "//span[text() = 'Пароли не совпадают']")

class HeaderLocators:
    USER_AVATAR = (By.XPATH, "//button[@class = 'circleSmall']")
    USER_NAME = (By.XPATH, "//h3[@class = 'profileText name']")
    LOGOUT_BTN = (By.XPATH, "//button[text() = 'Выйти']")
    MY_PROFILE_PAGE = (By.XPATH, "//h1[text() = 'Мой профиль']")

class LoginFormLocators:
    LOG_EMAIL_INPUT = (By.XPATH, "//input[@name = 'email' and @placeholder = 'Введите Email']")
    LOG_PASSWORD_INPUT = (By.XPATH, "//input[@name = 'password' and @placeholder = 'Пароль']")
    LOG_LOGIN_BTN = (By.XPATH, "//button[text() = 'Войти']")

class AdFormLocators:
    AUTH_ALERT_HEADER = (By.XPATH, "//h1[text() = 'Чтобы разместить объявление, авторизуйтесь']")
    TITLE_CONTAINER = (By.XPATH, "//div[./input[@name = 'name' and @placeholder = 'Название']]")
    TITLE_INPUT = (By.XPATH, "//input[@name = 'name' and @placeholder = 'Название']")
    DESCRIPTION_CONTAINER = (By.XPATH, "//div[./textarea[@name = 'description' and @placeholder = 'Описание товара']]")
    DESCRIPTION_INPUT = (By.XPATH, "//textarea[@name = 'description' and @placeholder = 'Описание товара']")
    PRICE_CONTAINER = (By.XPATH, "//div[./input[@name = 'price' and @placeholder = 'Стоимость']]")
    PRICE_INPUT = (By.XPATH, "//input[@name = 'price' and @placeholder = 'Стоимость']")
    CATEGORY_DROPDOWN = (By.XPATH, "//input[@name = 'category']/parent::div/button")
    CATEGORY_OPTION = (By.XPATH, "//button[./span[text() = 'Книги']]")
    CITY_DROPDOWN = (By.XPATH, "//input[@name = 'city']/parent::div/button")
    CITY_OPTION = (By.XPATH, "//button[./span[text() = 'Санкт-Петербург']]")
    CONDITION_RADIO = (By.XPATH, "//label[text() = 'Б/У']")
    PUBLISH_BTN = (By.XPATH, "//button[text() = 'Опубликовать']")
    MY_ADS_BLOCK = (By.XPATH, "//h2[text() = 'Портрет Дориана Грея']")