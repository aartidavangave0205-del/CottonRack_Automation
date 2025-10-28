from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class SearchPage(BasePage):
    SEARCH_ICON = (By.CSS_SELECTOR, "a.search-toggle")
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[type='search']")
    SEARCH_RESULTS = (By.CSS_SELECTOR, ".product")

    def open_search_bar(self):
        self.click(self.SEARCH_ICON)

    def enter_search_text(self, product_name):
        self.send_keys(self.SEARCH_INPUT, product_name)

    def press_enter(self):
        search_box = self.driver.find_element(*self.SEARCH_INPUT)
        search_box.submit()

    def get_search_results(self):
        products = self.driver.find_elements(*self.SEARCH_RESULTS)
        return [p.text for p in products if p.text.strip()]

    def is_result_displayed(self):
        return self.is_visible(self.SEARCH_RESULTS)
