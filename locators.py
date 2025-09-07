from selenium.webdriver.common.by import By

class MainPageLocators:
    """Локаторы для главной страницы сайта Аксон"""
    CONTACTS = (By.PARTIAL_LINK_TEXT, "Контакты и магазины")
    SUPPLIERS = (By.CSS_SELECTOR, "header nav > ul li:nth-child(3) a")


class ContactLocators:
    """Локаторы для страницы контактов сайта Аксон"""
    LOCATION = (By.CSS_SELECTOR, "header nav > div  span")
    EDIT_LOCATION = (By.XPATH, f'//div[div/span[text()="Ваш город "]]/div/ul/li/a/span[text()="Иваново"]')
    TITLE = (By.CSS_SELECTOR, "head title")
    ADDRESSES = (By.XPATH, '//div[h1[text() = "Контакты и магазины"]] /section[1]//address')


class SupplierLocators:
    """Локаторы для страницы поставщиков сайта Аксон"""
    RAERI = (By.CSS_SELECTOR, "a.raeri-logo")


class RaeriLocators:
    """Локаторы для главной страницы сайта Раери"""
    TECHNOLOGIES = (By.CSS_SELECTOR, "#technologies h2")
    IMAGES = (By.CSS_SELECTOR, "#technologies svg")