from locators import RaeriLocators
from pages.base_page import BasePage


class RaeriPage(BasePage):
    """Класс главной страницы сайта Раери"""
    def should_be_bloc_technologies(self, name_block):
        """Проверяет наличие блока Стек технологий"""
        assert self.browser.find_element(*RaeriLocators.TECHNOLOGIES).text == name_block, 'Блок "Стек технологий" не найден'

    def should_be_images_of_equal_size(self):
        """Проверяет размер картинок в блоке Стек технологий"""
        images = self.browser.find_elements(*RaeriLocators.IMAGES)
        list_img = [(i.get_attribute("wight"), i.get_attribute("height")) for i in images]
        assert len(set(list_img)) == 1, 'Картинки в блоке "Стек технологий" разного размера'