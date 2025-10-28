import pytest
from pages.search_page import SearchPage

@pytest.mark.usefixtures("setup")
class TestSearchModule:

    def test_search_valid_product(self):
        search_page = SearchPage(self.driver)
        search_page.open_search_bar()
        search_page.enter_search_text("dress")
        search_page.press_enter()
        assert search_page.is_result_displayed(), "No search results found!"
