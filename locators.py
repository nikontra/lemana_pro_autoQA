from selenium.webdriver.common.by import By

class MainPageLocators:
    CONTACTS = (By.PARTIAL_LINK_TEXT, "Контакты и магазины")


class ContactLocators:
    LOCATION = (By.CSS_SELECTOR, "header nav > div  span")
    EDIT_LOCATION = (By.XPATH, f'//div[div/span[text()="Ваш город "]]/div/ul/li/a/span[text()="Иваново"]')
    TITLE = (By.CSS_SELECTOR, "head title")
    ADDRESSES = (By.XPATH, '//div[h1[text() = "Контакты и магазины"]] /section[1]//address')