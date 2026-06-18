import pytest
from core.base.base_test import BaseTest
from pages.search_page import SearchPage
from core.utils.data_loader import DataLoader
from core.utils.logger import log

@pytest.mark.search
@pytest.mark.smoke
class TestBasicSearch(BaseTest):
    """
    Validates simple keyword queries and empty search behavior.
    """
    @pytest.fixture(autouse=True)
    def setup_search(self):
        self.search_page = SearchPage(self.driver)
        self.search_page.open(f"{self.env_config['base_url'].rstrip('/')}/search")

    def test_basic_keyword_search(self):
        log.info("Starting basic keyword search validation")
        data = DataLoader.load_json("data/test_data/search_data.json")
        term = data["keywords"]["basic"]

        # Run search query
        self.search_page.execute_search(term)

        # Assert results list contains matches
        count = self.search_page.get_search_results_count()
        assert count > 0, f"Expected some search results for '{term}' but got 0!"
        
        results = self.search_page.get_results_list()
        # Verify term exists in result text titles
        for title in results:
            assert term.lower() in title.lower(), f"Result title '{title}' did not match query '{term}'!"
        log.info(f"Successfully matched {count} items for query '{term}'")

    def test_empty_search_results(self):
        log.info("Starting empty search results validation")
        data = DataLoader.load_json("data/test_data/search_data.json")
        term = data["keywords"]["empty_result"]

        self.search_page.execute_search(term)

        # Assert no results alert visible and zero matches returned
        assert self.search_page.has_no_results_alert(), "No results alert was not visible!"
        assert self.search_page.get_search_results_count() == 0, "Expected search results count to be 0!"
        log.info("Empty search results page verification completed")
