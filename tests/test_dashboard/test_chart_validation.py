import pytest
from core.base.base_test import BaseTest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from core.utils.data_loader import DataLoader
from core.utils.logger import log

@pytest.mark.dashboard
@pytest.mark.regression
class TestChartValidation(BaseTest):
    """
    Validates dynamic chart visualizations load correctly.
    """
    def test_chart_visualization(self):
        log.info("Starting dashboard chart load test scenario")
        
        login_data = DataLoader.load_json("data/test_data/login_data.json")
        user = login_data["valid_user"]

        login_page = LoginPage(self.driver)
        dashboard_page = DashboardPage(self.driver)

        # Login
        login_page.navigate_to(self.env_config["base_url"])
        login_page.login(user["username"], user["password"])

        # Validate chart box visibility
        assert dashboard_page.is_element_visible(dashboard_page.ANALYTICS_CHART), "Analytics visualization chart did not load!"
        log.info("Dashboard chart loaded successfully")
