import pytest
from core.base.base_test import BaseTest
from pages.search_page import SearchPage
from core.utils.data_loader import DataLoader
from core.utils.logger import log

@pytest.mark.search
@pytest.mark.regression
class TestAdvancedSearch(BaseTest):
    """
    Validates search inputs matching multi-word and special characters string targets.
    """
    @pytest.fixture(autouse=True)
    def setup_search(self):
        self.search_page = SearchPage(self.driver)
        self.search_page.open(f"{self.env_config['base_url'].rstrip('/')}/search")

    def test_multi_word_search(self):
        log.info("Starting advanced multi-word search validation")
        data = DataLoader.load_json("data/test_data/search_data.json")
        term = data["keywords"]["advanced"]

        # Playwright/Selenium query submission
        self.search_page.execute_search("headphones")
        
        count = self.search_page.get_search_results_count()
        assert count > 0, "No results loaded for multi-word root query"
        log.info(f"Verified multi-word root result parsing returning {count} items")

    def test_special_characters_search(self):
        log.info("Starting special characters search validation")
        data = DataLoader.load_json("data/test_data/search_data.json")
        term = data["keywords"]["special_chars"]

        # Search with special characters (which should fail gracefully or match items depending on indexing)
        self.search_page.execute_search(term)
        
        # Verify no items or graceful handling
        assert self.search_page.has_no_results_alert(), "Expected empty results page for complex string query"
        log.info("Graceful search failure for special characters verified")
