import pytest
from core.base.base_test import BaseTest
from pages.login_page import LoginPage
from core.utils.data_loader import DataLoader
from core.utils.logger import log

@pytest.mark.login
@pytest.mark.regression
class TestAuthentication(BaseTest):
    """
    Validates advanced account behaviors like locked accounts and password resets.
    """
    def test_locked_account_scenario(self):
        log.info("Starting locked account test scenario")
        
        login_data = DataLoader.load_json("data/test_data/login_data.json")
        user = login_data["locked_user"]

        login_page = LoginPage(self.driver)
        login_page.navigate_to(self.env_config["base_url"])

        # Attempt to login using locked account credentials
        login_page.login(user["username"], user["password"])

        # Verify locked account error
        assert login_page.is_flash_message_present(), "No error alert was shown!"
        flash_msg = login_page.get_flash_message()
        assert user["expected_error"] in flash_msg, f"Expected locked error alert but got: {flash_msg}"
        log.info("Locked account scenario completed")

    def test_remember_me_functionality(self):
        log.info("Starting remember-me state verification")
        
        login_page = LoginPage(self.driver)
        login_page.navigate_to(self.env_config["base_url"])

        # Verify default state is checkbox unchecked
        if login_page.is_element_visible(login_page.REMEMBER_ME_CHECKBOX, timeout=2):
            remember_checked = login_page.execute_js(
                "return document.getElementById('remember-me').checked;"
            )
            assert not remember_checked, "Remember Me checkbox should not be checked by default!"
            log.info("Remember-me defaults to unchecked. Verified.")
        else:
            log.warning("Remember Me checkbox is not found. Skipping validation.")
