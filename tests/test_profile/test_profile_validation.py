import re
import pytest
from core.base.base_test import BaseTest
from pages.profile_page import ProfilePage
from core.utils.data_loader import DataLoader
from core.utils.logger import log

@pytest.mark.profile
@pytest.mark.regression
class TestProfileValidation(BaseTest):
    """
    Validates field formatting rules on user profile details.
    """
    def test_phone_number_formatting(self):
        log.info("Starting phone field regex pattern matching check")
        
        # Load validation data
        data = DataLoader.load_json("data/test_data/profile_data.json")
        pattern = data["validation_rules"]["phone_pattern"]
        
        profile_page = ProfilePage(self.driver)
        profile_page.open(f"{self.env_config['base_url'].rstrip('/')}/profile")

        active_phone = profile_page.phone_field.get_value()
        
        # Assert format match
        assert re.match(pattern, active_phone), f"Active phone number '{active_phone}' does not match pattern: {pattern}"
        log.info("Phone number formatting pattern matches. Verified.")
