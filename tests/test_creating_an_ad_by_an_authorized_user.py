from locators import MainPageLocators, RegistrationPageLocators
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from conftest import BASE_URL
import time

def test_creating_an_ad_by_an_authorized_user(driver, login_user_simple):

    driver.get(BASE_URL)

    driver.find_element(*MainPageLocators.CREATE_LISTING_BUTTON).click()
    
    # Явное ожидание элементов страницы размещения объявления
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(
        (By.CLASS_NAME, "createListing_title__IFtFs")))
    
    driver.find_element(*MainPageLocators.NAME).send_keys("Тестовое название")

    description_element = driver.find_element(*MainPageLocators.DESCRIPTION)
    driver.execute_script("arguments[0].scrollIntoView();", description_element)
    description_element.send_keys("Тестовое описание")

    price_element = driver.find_element(*MainPageLocators.PRICE)
    driver.execute_script("arguments[0].scrollIntoView();", price_element)
    price_element.send_keys(1000)

    # Сначала найдем контейнер категории и проскроллим к нему
    category_container = WebDriverWait(driver, 10).until(
        expected_conditions.presence_of_element_located((MainPageLocators.CATEGORY_CONTAINER))
    )
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", category_container)
    
    # Теперь ищем стрелку внутри контейнера
    arrow_button = WebDriverWait(driver, 10).until(
        expected_conditions.element_to_be_clickable((MainPageLocators.CATEGORY_ARROW))
    )
    arrow_button.click()
    
    # Ждем появления выпадающего списка
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located((MainPageLocators.CATEGORY_DROPDOWN))
    )
    
    # Выбираем категорию "Книги"
    book_option = WebDriverWait(driver, 10).until(
        expected_conditions.element_to_be_clickable((MainPageLocators.CATEGORY_OPTION))
    )
    book_option.click()

    # Находим контейнер города 
    city_container = WebDriverWait(driver, 10).until(
        expected_conditions.presence_of_element_located(MainPageLocators.CITY_CONTAINER))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", city_container)

    # Кликаем по стрелке города 
    city_arrow = WebDriverWait(driver, 10).until(
        expected_conditions.element_to_be_clickable(MainPageLocators.CITY_ARROW))
    city_arrow.click()

    # Ждем появления выпадающего списка города
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(MainPageLocators.CITY_DROPDOWN))
    
    # Выбираем город "Санкт-Петербург"
    spb_option = WebDriverWait(driver, 10).until(
        expected_conditions.element_to_be_clickable((MainPageLocators.CITY_OPTION))
    )
    spb_option.click()

    # Выбор состояния
    condition = WebDriverWait(driver, 10).until(
        expected_conditions.element_to_be_clickable((MainPageLocators.CONDITION)))
    condition.click()

    # Опубликовываем
    publish_button = WebDriverWait(driver, 10).until(
        expected_conditions.presence_of_element_located(MainPageLocators.PUBLISH_BUTTON)
    )
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", publish_button)
    
    # Ждем пока кнопка станет кликабельной и кликаем
    publish_button = WebDriverWait(driver, 10).until(
        expected_conditions.element_to_be_clickable(MainPageLocators.PUBLISH_BUTTON))
    publish_button.click()

    time.sleep(5)

    # Явное ожидание аватара
    avatar = WebDriverWait(driver, 15).until(
        expected_conditions.element_to_be_clickable(MainPageLocators.USER_AVATAR))
    avatar.click()

    time.sleep(5)
    
    # Ждем загрузки страницы профиля
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located((MainPageLocators.MY_LISTINGS_TITLE)))
    
    # Скроллим к блоку "Мои объявления"
    my_listings_title = WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located((MainPageLocators.MY_LISTINGS_TITLE)))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", my_listings_title)

    # Проверяем, что в блоке есть карточки объявлений
    cards = driver.find_elements(By.CSS_SELECTOR, "div.card")
    assert len(cards) > 0

    # Проверяем, что в карточке указан правильный город (Санкт-Петербург)
    city_element = driver.find_elements(By.XPATH, "//div[contains(@class, 'card')]//h3[contains(text(), 'Санкт-Петербург')]")
    assert len(city_element) > 0

    price_element = driver.find_elements(By.XPATH, "//div[contains(@class, 'card')]//h2")
    assert len(price_element) > 0
    

