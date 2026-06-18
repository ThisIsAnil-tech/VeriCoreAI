import pytest
from core.base.base_test import BaseTest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from core.utils.data_loader import DataLoader
from core.utils.logger import log

@pytest.mark.login
@pytest.mark.smoke
class TestValidLogin(BaseTest):
    """
    Validates positive user authentication workflows using valid credentials.
    """
    def test_valid_login_flows(self):
        log.info("Starting valid login test scenario")
        
        # Load user login data
        login_data = DataLoader.load_json("data/test_data/login_data.json")
        user = login_data["valid_user"]

        login_page = LoginPage(self.driver)
        dashboard_page = DashboardPage(self.driver)

        # Step 1: Open Login Page
        login_page.navigate_to(self.env_config["base_url"])
        assert "Login" in login_page.get_page_title(), "Login page title mismatch!"

        # Step 2: Perform Login
        login_page.login(user["username"], user["password"], remember_me=True)

        # Step 3: Validate Redirection to Dashboard
        assert dashboard_page.is_dashboard_loaded(), "Dashboard failed to load after login!"
        assert "/dashboard" in dashboard_page.get_current_url(), "Failed to redirect to dashboard URL!"
        log.info("Valid login test scenario completed successfully")
