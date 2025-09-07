class BasePage:
    """Базовый класс станиц"""
    def __init__(self, browser, url):
        self.browser = browser
        self.url = url


    def open(self):
        """Метод открытия страниц"""
        self.browser.get(self.url)
