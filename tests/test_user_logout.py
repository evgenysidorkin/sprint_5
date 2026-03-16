from locators import MainPageLocators, RegistrationPageLocators, LoginPageLocators
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from conftest import BASE_URLS

def test_users_logout(driver, login_user_simple):

    # Явное ожидание загрузки страницы
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(
        (By.XPATH, "//button[contains(text(), 'Выйти')]")))
    
    driver.find_element(*MainPageLocators.LOGOUT_BUTTON).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (MainPageLocators.LOGIN_REGISTRATION_BUTTON)))
    
    login_button = driver.find_element(*MainPageLocators.LOGIN_REGISTRATION_BUTTON)
    assert login_button.is_displayed()

    
