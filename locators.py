from selenium.webdriver.common.by import By

# Локаторы для страницы входа
class LoginPageLocators:
    # Поиск поле email в окне Войти
    EMAIL_INPUT = (By.NAME, "email")
    # Поиск поле пароль в окне Войти
    PASSWORD_INPUT = (By.NAME, "password")
    # Поиск кнопки войти в окне Войти
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")

# Локаторы для страницы регистрации
class RegistrationPageLocators:
     # Поиск кнопки "Нет аккаунта"
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Нет аккаунта']")
    # Поиск email
    EMAIL_INPUT = (By.NAME, "email")
    # Поиск пароль
    PASSWORD_INPUT = (By.NAME, "password")
     # Поиск повторить пароль по плейсхолдер
    CONFIRM_PASSWORD_INPUT = (By.XPATH, "//input[@placeholder='Повторите пароль']")
     # Поиск кнопки создать аккаунт
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Создать аккаунт']")

# Локаторы для главной страницы
class MainPageLocators:
    # Поиск кнопки "Вход и регистрация"
    LOGIN_REGISTRATION_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")
    # Поиск кнопки выйти
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выйти')]")
    # Поиск элемента user name
    USER_NAME = (By.CSS_SELECTOR, "h3.profileText.name")
    # Поиск элемента аватар
    USER_AVATAR = (By.CSS_SELECTOR, "button.circleSmall")
    # Поиск элемента разместить объявление
    CREATE_LISTING_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")
    # Поиск элемента название
    NAME = (By.NAME, "name")
    # Поиск элемента описание
    DESCRIPTION = (By.XPATH, "//textarea[@name='description']")
    # Поиск Элемента стоимость
    PRICE = (By.NAME, "price")
    # Контейнер категории (весь блок дропдауна)
    CATEGORY_CONTAINER = (By.CSS_SELECTOR, "div.dropDownMenu_dropMenu__sBxhz")
    # Кнопка-стрелка внутри контейнера категории
    CATEGORY_ARROW = (By.CSS_SELECTOR, "div.dropDownMenu_dropMenu__sBxhz button")
    # Выпадающий список с опциями категорий
    CATEGORY_DROPDOWN = (By.CSS_SELECTOR, "div.dropDownMenu_options__CmHmm")
    # Выбор категории
    CATEGORY_OPTION = (By.XPATH, "//button[span[text()='Книги']]")
    # Контейнер города
    CITY_CONTAINER = (By.CSS_SELECTOR, "div.dropDownMenu_dropMenu__sBxhz") 
    # Кнопка-стрелка для города 
    CITY_ARROW = (By.XPATH, '//*[@id="root"]/div/div[2]/div/form/div[3]/div[1]/button')
    # Выпадающий список города 
    CITY_DROPDOWN = (By.CSS_SELECTOR, "div.dropDownMenu_options__CmHmm")
    # Выбор города
    CITY_OPTION = (By.XPATH, "//button[span[text()='Санкт-Петербург']]")
    # Выбор состояния
    CONDITION = (By.XPATH, "//label[text()='Новый']")
    # Поиск кнопки опубликовать
    PUBLISH_BUTTON = (By.XPATH, "//button[text()='Опубликовать']")
    
    MY_LISTINGS_TITLE = (By.XPATH, "//h1[text()='Мои объявления']")

