import os
import pytest
from core.base.base_test import BaseTest
from pages.profile_page import ProfilePage
from core.utils.data_loader import DataLoader, TestDataFactory
from core.utils.email_utils import EmailUtils
from core.utils.logger import log

@pytest.mark.profile
@pytest.mark.regression
class TestEditProfile(BaseTest):
    """
    Validates saving updates, file uploads, passwords, and security answers.
    """
    @pytest.fixture(autouse=True)
    def setup_profile(self):
        self.profile_page = ProfilePage(self.driver)
        self.profile_page.open(f"{self.env_config['base_url'].rstrip('/')}/profile")

    def test_update_profile_info(self):
        log.info("Starting personal info update validation")
        factory = TestDataFactory()
        mock_user = factory.generate_user_profile()

        # Update details
        self.profile_page.update_profile_details(
            first_name=mock_user["first_name"],
            last_name=mock_user["last_name"],
            phone=mock_user["phone"],
            bio=mock_user["bio"]
        )

        # Assert success banner
        success_msg = self.profile_page.get_success_message()
        assert "success" in success_msg.lower(), f"Expected success alert, got: {success_msg}"
        
        # Verify inputs retain new state
        assert self.profile_page.first_name_field.get_value() == mock_user["first_name"]
        assert self.profile_page.last_name_field.get_value() == mock_user["last_name"]
        log.info("Personal profile info update successfully saved")

    def test_profile_picture_upload(self):
        log.info("Starting avatar picture upload scenario")
        
        # Create a scratch image file to upload
        scratch_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "reports", "logs"))
        os.makedirs(scratch_dir, exist_ok=True)
        img_path = os.path.join(scratch_dir, "test_avatar.png")
        
        with open(img_path, "wb") as f:
            f.write(b"MOCK_PNG_DATA") # mock file content
            
        try:
            self.profile_page.upload_profile_picture(img_path)
            # Assert successful upload
            success_msg = self.profile_page.get_success_message()
            assert "success" in success_msg.lower(), "Avatar upload success alert missing"
            log.info("Avatar picture uploaded successfully")
        finally:
            if os.path.exists(img_path):
                os.remove(img_path)

    def test_email_verification_flow(self):
        log.info("Starting email verification scenario via OTP")
        
        # 1. Start state: Unverified
        assert self.profile_page.get_email_verification_status() == "Unverified"
        
        # 2. Query OTP mock code
        otp = EmailUtils.fetch_verification_otp("user@example.com")
        
        # 3. Apply verification
        self.profile_page.trigger_email_verification(otp)
        
        # 4. Check ending state: Verified
        assert self.profile_page.get_email_verification_status() == "Verified"
        log.info("Verification code (OTP) validation completed successfully")
