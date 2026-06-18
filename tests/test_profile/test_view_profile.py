import pytest
from core.base.base_test import BaseTest
from pages.profile_page import ProfilePage
from core.utils.logger import log

@pytest.mark.profile
@pytest.mark.smoke
class TestViewProfile(BaseTest):
    """
    Validates current profile defaults load correctly on screen.
    """
    def test_default_profile_values(self):
        log.info("Starting default profile view verification")
        profile_page = ProfilePage(self.driver)
        profile_page.open(f"{self.env_config['base_url'].rstrip('/')}/profile")

        # Check default profile details loaded
        assert profile_page.first_name_field.get_value() == "John", "First name default loaded incorrect!"
        assert profile_page.last_name_field.get_value() == "Doe", "Last name default loaded incorrect!"
        assert profile_page.phone_field.get_value() == "+1-555-0199", "Phone number loaded incorrect!"
        assert "QA" in profile_page.bio_field.get_value(), "Bio loaded incorrect!"
        log.info("Default profile details verification completed")
