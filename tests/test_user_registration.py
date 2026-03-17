
from locators import MainPageLocators, RegistrationPageLocators, LoginPageLocators
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from conftest import BASE_URL


def test_registration_user(test_email, driver):
    
    driver.get(BASE_URL)
    
    # Найти кнопку "Вход и регистрация" и кликнуть по ней
    driver.find_element(*MainPageLocators.LOGIN_REGISTRATION_BUTTON).click()

    # Явное ожидание открытия окна "Войти"
    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (LoginPageLocators.LOGIN_POPUP)))

    # Найти кнопку "Нет аккаунта" и нажать её
    driver.find_element(*RegistrationPageLocators.NO_ACCOUNT_BUTTON).click()

    # Явное ожидание открытия окна "Зарегестрироваться"
    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (RegistrationPageLocators.REGISTRATION_POPUP)))

    # Заполняю поля авторизации
    driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(test_email)
    driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys("123")
    driver.find_element(*RegistrationPageLocators.CONFIRM_PASSWORD_INPUT).send_keys("123")

    # Нажать кнопку создать аккаунт
    driver.find_element(*RegistrationPageLocators.CREATE_ACCOUNT_BUTTON).click()

    # Явное ожидание загрузки страницы
    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (MainPageLocators.LOGO)))

    # Поиск элемента автар пользователя
    user_avatar_elements = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (MainPageLocators.USER_AVATAR)))
    
    # Поиск элемента имя юзера
    user_name_elements = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (MainPageLocators.USER_NAME)))
    
    assert user_avatar_elements is not None and user_name_elements.text == 'User.'
    