from locators import MainPageLocators, RegistrationPageLocators, LoginPageLocators
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from conftest import BASE_URL

def test__reating_an_ad_by_an_unauthorized_user(driver):

    driver.get(BASE_URL)

    driver.find_element(*MainPageLocators.CREATE_LISTING_BUTTON).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(
        (LoginPageLocators.AUTHORIZATION_POPUP)))
    
    title = driver.find_element(*LoginPageLocators.POPUP_TITLE)

    expected_title = "Чтобы разместить объявление, авторизуйтесь"
    
    assert title.text == expected_title 