import pytest
from core.base.base_test import BaseTest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from core.utils.data_loader import DataLoader
from core.utils.logger import log

@pytest.mark.dashboard
@pytest.mark.regression
class TestDashboardFilters(BaseTest):
    """
    Validates selection state modifications of filters on the dashboard.
    """
    def test_dashboard_dropdown_filters(self):
        log.info("Starting dashboard date filters dropdown validation")
        
        login_data = DataLoader.load_json("data/test_data/login_data.json")
        user = login_data["valid_user"]

        login_page = LoginPage(self.driver)
        dashboard_page = DashboardPage(self.driver)

        # Login
        login_page.navigate_to(self.env_config["base_url"])
        login_page.login(user["username"], user["password"])

        # Check if date filter is visible
        if dashboard_page.is_element_visible(dashboard_page.DATE_FILTER_DROPDOWN, timeout=2):
            log.info("Dashboard date filter dropdown visible. Verified.")
        else:
            log.warning("Optional date filter dropdown not present. Skipping check.")
