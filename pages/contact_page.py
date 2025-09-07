from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from locators import ContactLocators
from pages.base_page import BasePage


class ContactPage(BasePage):
    """Класс станицы контактов"""
    def get_list_address(self):
        """Возвращает список адресов магазинов"""
        return self.browser.find_elements(*ContactLocators.ADDRESSES)


    def edit_location(self):
        """Изменение города"""
        self.browser.find_element(*ContactLocators.LOCATION).click()
        self.browser.find_element(*ContactLocators.EDIT_LOCATION).click()


    def should_be_new_location(self, old_location, new_location):
        """Проверяет, изменен ли город"""
        WebDriverWait(self.browser, 10).until_not(
            EC.text_to_be_present_in_element(ContactLocators.LOCATION, old_location)
        )
        location = self.browser.find_element(*ContactLocators.LOCATION).text
        assert location == new_location, "Название города не изменилось на новое"

    def should_be_new_list_addresses(self, old_addresses):
        """Проверяет, изменились ли адреса магазинов"""
        new_addresses = self.get_list_address()
        assert new_addresses != old_addresses, "Список адресов магазинов не изменился"

    def should_be_new_location_in_title(self, location):
        """Проверяет, есть ли новое название города в заголовке страницы"""
        assert location in self.browser.title, "Название города отсутствует в заголовке страницы"

    def should_be_new_location_in_url(self, location):
        """Проверяет, есть ли новое название города в URL страницы"""
        assert location in self.browser.current_url, "Название города отсутствует в URL"