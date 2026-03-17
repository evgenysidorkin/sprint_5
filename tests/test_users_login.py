from locators import MainPageLocators, RegistrationPageLocators, LoginPageLocators
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from conftest import BASE_URL

def test_users_login(driver, registered_user_simple):
    
    driver.get(BASE_URL)

    # Найти кнопку "Вход и регистрация" и кликнуть по ней
    driver.find_element(*MainPageLocators.LOGIN_REGISTRATION_BUTTON).click()
    
    email = registered_user_simple["email"]
    password = registered_user_simple["password"]

    # Заполняю поля авторизации
    driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)

    # Нажать кнопку войти 
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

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