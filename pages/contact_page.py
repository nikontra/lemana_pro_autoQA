from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from locators import ContactLocators
from pages.base_page import BasePage


class ContactPage(BasePage):
    def get_list_address(self):
        return self.browser.find_elements(*ContactLocators.ADDRESSES)


    def edit_location(self):
        self.browser.find_element(*ContactLocators.LOCATION).click()
        self.browser.find_element(*ContactLocators.EDIT_LOCATION).click()


    def should_be_new_location(self, old_location, new_location):
        WebDriverWait(self.browser, 10).until_not(
            EC.text_to_be_present_in_element(ContactLocators.LOCATION, old_location)
        )
        location = self.browser.find_element(*ContactLocators.LOCATION).text
        assert location == new_location, "Название города не изменилось на новое"

    def should_be_new_list_addresses(self, old_addresses):
        new_addresses = self.get_list_address()
        assert new_addresses != old_addresses, "Список адресов магазинов не изменился"

    def should_be_new_location_in_title(self, location):
        assert location in self.browser.title, "Название города отсутствует в заголовке страницы"

    def should_be_new_location_in_url(self, location):
        assert location in self.browser.current_url, "Название города отсутствует в URL"