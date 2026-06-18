import pytest
from core.base.base_test import BaseTest
from pages.login_page import LoginPage
from core.utils.data_loader import DataLoader
from core.utils.logger import log

@pytest.mark.login
@pytest.mark.regression
class TestInvalidLogin(BaseTest):
    """
    Validates negative user authentication workflows using invalid inputs.
    """
    @pytest.fixture(autouse=True)
    def setup_login_page(self):
        self.login_page = LoginPage(self.driver)
        self.login_page.navigate_to(self.env_config["base_url"])

    def test_invalid_login_scenarios(self):
        log.info("Starting parameterized invalid login scenarios")
        
        # Load user login data
        login_data = DataLoader.load_json("data/test_data/login_data.json")
        invalid_list = login_data["invalid_users"]

        for case in invalid_list:
            log.info(f"Testing invalid login for user '{case['username']}'")
            self.login_page.login(case["username"], case["password"])
            
            # Verify error message shows up on failure
            assert self.login_page.is_flash_message_present(), "No error alert was shown!"
            flash_msg = self.login_page.get_flash_message()
            assert case["expected_error"] in flash_msg, f"Expected error '{case['expected_error']}' but got '{flash_msg}'"
            
        log.info("Completed all invalid login scenarios")
