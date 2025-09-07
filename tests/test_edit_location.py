import json

from pages.contact_page import ContactPage
from pages.main_page import MainPage

with open('test_data/data.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

def test_edit_location(browser):
    """Тест проверяет, изменяется ли город и список адресов магазинов"""
    main_page = MainPage(browser, data["URL_MAIN"])
    main_page.open()
    main_page.check_location(data["LOCATION"])
    main_page.go_to_contact()
    contact_page = ContactPage(browser, browser.current_url)
    addresses = contact_page.get_list_address()
    contact_page.edit_location()
    contact_page.should_be_new_location(data["LOCATION"], data["NEW_LOCATION"])
    contact_page.should_be_new_list_addresses(addresses)
    contact_page.should_be_new_location_in_title(data["NEW_LOCATION"])
    contact_page.should_be_new_location_in_url(data["NEW_LOCATION_EN"])
