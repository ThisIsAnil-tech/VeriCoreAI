import pytest
from core.base.base_test import BaseTest
from pages.search_page import SearchPage
from core.utils.data_loader import DataLoader
from core.utils.logger import log

@pytest.mark.search
@pytest.mark.regression
class TestSearchFilters(BaseTest):
    """
    Validates sorting dropdown and category checkboxes combinations.
    """
    @pytest.fixture(autouse=True)
    def setup_search(self):
        self.search_page = SearchPage(self.driver)
        self.search_page.open(f"{self.env_config['base_url'].rstrip('/')}/search")

    def test_apply_sort_and_category_filters(self):
        log.info("Starting sort and checkbox validation test scenario")
        data = DataLoader.load_json("data/test_data/search_data.json")
        
        sort_option = data["filters"]["sort_options"][0] # "Price: Low to High"

        # Apply search and filters
        self.search_page.execute_search("Laptop")
        self.search_page.apply_filters(sort_by=sort_option, category=True)

        # Assert selection matches configuration
        selected_sort = self.search_page.sort_dropdown.get_selected_text()
        assert sort_option == selected_sort, f"Dropdown selection mismatch: Expected '{sort_option}' but active is '{selected_sort}'"

        # Verify items loaded correctly
        count = self.search_page.get_search_results_count()
        assert count > 0, "No filtered items returned"
        log.info(f"Verified filtered search results list returning {count} items under Low to High sort")
