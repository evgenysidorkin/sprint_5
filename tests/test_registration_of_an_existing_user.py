from locators import MainPageLocators, RegistrationPageLocators, LoginPageLocators
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from conftest import BASE_URL

def test_registration_of_an_exiting_user(driver, registered_user_simple):
    
    driver.get(BASE_URL)
    
    # Найти кнопку "Вход и регистрация" и кликнуть по ней
    driver.find_element(*MainPageLocators.LOGIN_REGISTRATION_BUTTON).click()

    # Явное ожидание открытия окна "Войти"
    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (LoginPageLocators.LOGIN_POPUP)))

    # Найти кнопку "Нет аккаунта" и нажать её
    driver.find_element(*RegistrationPageLocators.NO_ACCOUNT_BUTTON).click()

    email = registered_user_simple["email"]
    password = registered_user_simple["password"]

    # Заполняю поля авторизации
    driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*RegistrationPageLocators.CONFIRM_PASSWORD_INPUT).send_keys(password)

    # Нажать кнопку создать аккаунт
    driver.find_element(*RegistrationPageLocators.CREATE_ACCOUNT_BUTTON).click() 

    WebDriverWait(driver, 5).until(
        expected_conditions.presence_of_element_located((RegistrationPageLocators.ERROR_MESSAGE)))

    # Проверяем наличие красной подсветки для всех полей
    error_containers = driver.find_elements(*RegistrationPageLocators.ERROR_CONTAINERS)
    assert len(error_containers) == 3

    # Проверяем сообщение об ошибке под полем email
    email_error_message = driver.find_element(*RegistrationPageLocators.EMAIL_ERROR_MESSAGE)
    assert email_error_message.text == "Ошибка"