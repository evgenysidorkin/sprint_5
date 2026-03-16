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
        (By.CSS_SELECTOR, "svg.header_logo__yAp5Y")))

    # Поиск элемента автар пользователя
    avatar = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (By.CSS_SELECTOR, "button.circleSmall")))
    
    # Поиск элемента имя юзера
    username = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (By.CSS_SELECTOR, "h3.profileText.name")))
    
    assert avatar is not None and username.text == 'User.'