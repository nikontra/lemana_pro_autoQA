from locators import SupplierLocators
from pages.base_page import BasePage


class SuppliersPage(BasePage):
    """Класс страницы поставщиков"""
    def go_to_raeri(self):
        """Переход на главную страницу сайта Раери"""
        self.browser.find_element(*SupplierLocators.RAERI).click()
        self.browser.switch_to.window(self.browser.window_handles[1])