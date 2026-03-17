from selenium.webdriver.common.by import By

# Локаторы для страницы входа
class LoginPageLocators:
    # Модальное окно входа 
    LOGIN_POPUP = (By.CSS_SELECTOR, "form.popUp_shell__LuyqR")
    # поле email в окне Войти
    EMAIL_INPUT = (By.NAME, "email")
    # поле пароль в окне Войти
    PASSWORD_INPUT = (By.NAME, "password")
    # кнопка войти в окне Войти
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    # Модальное окно авторизации
    AUTHORIZATION_POPUP = (By.CLASS_NAME, "popUp_shell__LuyqR")
    # Заголовок модального окна авторизации
    POPUP_TITLE = (By.CSS_SELECTOR, ".popUp_shell__LuyqR h1.h1")

# Локаторы для страницы регистрации
class RegistrationPageLocators:
    # кнопка "Нет аккаунта"
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Нет аккаунта']")
    # email
    EMAIL_INPUT = (By.NAME, "email")
    # пароль
    PASSWORD_INPUT = (By.NAME, "password")
    # повторить пароль 
    CONFIRM_PASSWORD_INPUT = (By.XPATH, "//input[@placeholder='Повторите пароль']")
    # кнопка создать аккаунт
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Создать аккаунт']")
    # Сообщение об ошибке / красная подсветка поля
    ERROR_MESSAGE = (By.CSS_SELECTOR, "div.input_inputError__fLUP9")
    # Контейнеры с ошибками для всех полей
    ERROR_CONTAINERS = (By.CSS_SELECTOR, "div.popUp_inputColumn__RgD8n div.input_inputError__fLUP9")
    # Сообщение об ошибке под полем email
    EMAIL_ERROR_MESSAGE = (By.XPATH, "//input[@name='email']/ancestor::div[contains(@class, 'popUp_inputColumn__RgD8n')]//span[contains(@class, 'input_span__yWPqB')]")
    # Окно регистрации
    REGISTRATION_POPUP = (By.CSS_SELECTOR, "div.popUp_inputColumn__RgD8n")

# Локаторы для главной страницы
class MainPageLocators:
    # кнопка "Вход и регистрация"
    LOGIN_REGISTRATION_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")
    # кнопка выйти
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выйти')]")
    # Хедер старницы авторизованного пользователя
    LOGO = (By.CSS_SELECTOR, "svg.header_logo__yAp5Y")
    # элемент user name
    USER_NAME = (By.CSS_SELECTOR, "h3.profileText.name")
    # элемент аватар
    USER_AVATAR = (By.CSS_SELECTOR, "button.circleSmall")
    # элемент разместить объявление
    CREATE_LISTING_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")
    # элемент название
    NAME = (By.NAME, "name")
    # элемент описание
    DESCRIPTION = (By.XPATH, "//textarea[@name='description']")
    # Элемент стоимость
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
    # Мои объявления
    MY_LISTINGS_TITLE = (By.XPATH, "//h1[text()='Мои объявления']")
    # Цена в карточке объявления
    CARD_PRICE = (By.XPATH, "//div[contains(@class, 'card')]//h2")
    # Город в карточке объявления
    CARD_CITY = (By.XPATH, "//div[contains(@class, 'card')]//h3")
    # Карточки объявлений
    CARD = (By.CSS_SELECTOR, "div.card")
    # Заголовок страницы создания объявления
    CREATE_LISTING_TITLE = (By.CLASS_NAME, "createListing_title__IFtFs")

