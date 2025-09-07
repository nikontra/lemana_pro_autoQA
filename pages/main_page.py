from locators import ContactLocators, MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    """Класс главной станицы"""
    def get_location(self):
        """Возвращает название города"""
        return  self.browser.find_element(*ContactLocators.LOCATION).text

    def go_to_contact(self):
        """Переход на страницу контактов"""
        self.browser.find_element(*MainPageLocators.CONTACTS).click()

    def go_to_suppliers(self):
        """Переход на страницу поставщиков"""
        self.browser.find_element(*MainPageLocators.SUPPLIERS).click()

    def check_location(self, location):
        """Проверяет правильный ли город в локации"""
        assert self.get_location() == location, "Название города отображается не верно"