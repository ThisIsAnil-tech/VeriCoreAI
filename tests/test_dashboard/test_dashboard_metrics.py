import pytest
from core.base.base_test import BaseTest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from core.utils.data_loader import DataLoader
from core.utils.logger import log

@pytest.mark.dashboard
@pytest.mark.smoke
class TestDashboardMetrics(BaseTest):
    """
    Validates metrics accuracy and panel loadings on dashboard interface.
    """
    def test_metrics_and_navigation(self):
        log.info("Starting dashboard metrics and sidebar validations")
        
        login_data = DataLoader.load_json("data/test_data/login_data.json")
        user = login_data["valid_user"]

        login_page = LoginPage(self.driver)
        dashboard_page = DashboardPage(self.driver)

        # 1. Login
        login_page.navigate_to(self.env_config["base_url"])
        login_page.login(user["username"], user["password"])

        # 2. Check metrics card visibility
        assert dashboard_page.is_dashboard_loaded(), "Dashboard components failed to load!"
        
        # 3. Read specific card metrics values
        total_users = dashboard_page.get_total_users()
        revenue = dashboard_page.get_revenue()

        assert total_users == "1,245", f"Expected '1,245' users but got '{total_users}'"
        assert revenue == "$45,230", f"Expected '$45,230' revenue but got '{revenue}'"
        log.info(f"Verified Dashboard Metrics: Users={total_users}, Revenue={revenue}")

        # 4. Trigger data export
        dashboard_page.trigger_export()
        notify = dashboard_page.get_notification_message()
        assert "success" in notify.lower(), "Expected success notification after export!"
        log.info("Dashboard export verification completed successfully")
