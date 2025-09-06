import random

import pytest
from selenium import webdriver


@pytest.fixture
def browser():
    user_agents = [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 '
        'Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36'
    ]

    options = webdriver.ChromeOptions()
    options.add_argument(f'--user-agent={random.choice(user_agents)}')
    # options.add_argument("--disable-blink-features=AutomationControlled")

    browser = webdriver.Chrome(options=options)
    browser.delete_all_cookies()
    browser.implicitly_wait(10)
    yield browser
    browser.quit()