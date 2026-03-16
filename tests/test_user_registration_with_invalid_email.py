from locators import MainPageLocators
from locators import RegistrationPageLocators
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from conftest import BASE_URL


def test_registration_user_invalid_email(driver):
    
    driver.get(BASE_URL)
    
    # Найти кнопку "Вход и регистрация" и кликнуть по ней
    driver.find_element(*MainPageLocators.LOGIN_REGISTRATION_BUTTON).click()

    # Явное ожидание открытия окна "Войти"
    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (By.CSS_SELECTOR, "form.popUp_shell__LuyqR")))

    # Найти кнопку "Нет аккаунта" и нажать её
    driver.find_element(*RegistrationPageLocators.NO_ACCOUNT_BUTTON).click()

    # Явное ожидание открытия окна "Зарегестрироваться"
    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (By.CSS_SELECTOR, "div.popUp_inputColumn__RgD8n")))

    # Заполняю поля авторизации
    driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys("abc123.mail,ru")
    driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys("123")
    driver.find_element(*RegistrationPageLocators.CONFIRM_PASSWORD_INPUT).send_keys("123")

    # Нажать кнопку создать аккаунт
    driver.find_element(*RegistrationPageLocators.CREATE_ACCOUNT_BUTTON).click()

    WebDriverWait(driver, 5).until(
        expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "div.input_inputError__fLUP9")))

    # Проверяем наличие красной подсветки для всех полей
    error_containers = driver.find_elements(By.CSS_SELECTOR, "div.popUp_inputColumn__RgD8n div.input_inputError__fLUP9")
    assert len(error_containers) == 3

    # Проверяем сообщение об ошибке под полем email
    email_error_message = driver.find_element(By.XPATH, "//input[@name='email']/ancestor::div[contains(@class, 'popUp_inputColumn__RgD8n')]//span[contains(@class, 'input_span__yWPqB')]")
    assert email_error_message.text == "Ошибка"

    
    


     