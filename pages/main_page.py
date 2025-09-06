from selenium.webdriver.common.by import By

from locators import ContactLocators, MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    def get_location(self):
        return  self.browser.find_element(*ContactLocators.LOCATION).text

    def go_to_contact(self):
        self.browser.find_element(*MainPageLocators.CONTACTS).click()

    def check_location(self, location):
        assert self.get_location() == location, "Название города отображается не верно"