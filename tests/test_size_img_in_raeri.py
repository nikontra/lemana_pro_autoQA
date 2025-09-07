import json
import time

from pages.main_page import MainPage
from pages.raeri_page import RaeriPage
from pages.suppliers_page import SuppliersPage

with open("test_data/data.json", "r", encoding="utf-8") as f:
    data = json.load(f)


def test_size_img_in_raeri(browser):
    """Тест проверяет одинаковый ли размер картинок на сайте Раери в блоке Стек технологий"""
    main_page = MainPage(browser, data["URL_MAIN"])
    main_page.open()
    main_page.go_to_suppliers()
    suppliers_page = SuppliersPage(browser, browser.current_url)
    suppliers_page.go_to_raeri()
    raeri_page = RaeriPage(browser, browser.current_url)
    raeri_page.should_be_bloc_technologies(data["NAME_BLOCK_TECHNOLOGIES"])
    raeri_page.should_be_images_of_equal_size()
