import pytest
from locators import MainPageLocators, LoginPageLocators, RegistrationPageLocators
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from faker import Faker


fake = Faker()
BASE_URL = 'https://qa-desk.stand.praktikum-services.ru/'

# Фикстура для запуска и закрытия браузера
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    
    yield driver
    
    driver.quit()

# Фикстура для рандомного email
@pytest.fixture
def test_email():
    return fake.email()

@pytest.fixture
def registered_user_simple(driver, test_email):
    driver.get(BASE_URL)
    
    password = "123"

    # Регистрация
    driver.find_element(*MainPageLocators.LOGIN_REGISTRATION_BUTTON).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (By.CSS_SELECTOR, "form.popUp_shell__LuyqR")))

    driver.find_element(*RegistrationPageLocators.NO_ACCOUNT_BUTTON).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (By.CSS_SELECTOR, "div.popUp_inputColumn__RgD8n")))
    
    driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(test_email)
    driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*RegistrationPageLocators.CONFIRM_PASSWORD_INPUT).send_keys(password)

    driver.find_element(*RegistrationPageLocators.CREATE_ACCOUNT_BUTTON).click()

    return {"email": test_email, "password": password}

@pytest.fixture
def logout_user(driver, registered_user_simple):
    yield
    driver.find_element(*MainPageLocators.LOGOUT_BUTTON).click()

@pytest.fixture
def login_user_simple(driver, registered_user_simple):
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

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (MainPageLocators.LOGOUT_BUTTON)))
    return registered_user_simple