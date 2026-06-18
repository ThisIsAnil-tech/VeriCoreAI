from core.base.base_page import BasePage
from core.elements.button import Button
from core.elements.input import Input
from core.elements.dropdown import Dropdown

class ProfilePage(BasePage):
    """
    Profile Management Page POM.
    Wraps user detail fields, picture uploads, password changes, security questions.
    """
    # Locators
    FIRST_NAME_INPUT = "css=#first-name"
    LAST_NAME_INPUT = "css=#last-name"
    PHONE_INPUT = "css=#phone"
    BIO_INPUT = "css=#bio"
    SAVE_PROFILE_BUTTON = "css=#save-profile-btn"
    
    # Password Change Section
    OLD_PASSWORD_INPUT = "css=#old-password"
    NEW_PASSWORD_INPUT = "css=#new-password"
    CONFIRM_PASSWORD_INPUT = "css=#confirm-password"
    CHANGE_PASSWORD_BUTTON = "css=#change-password-btn"

    # Profile Picture Upload
    PICTURE_FILE_INPUT = "css=#profile-picture-upload"
    UPLOAD_SUBMIT_BUTTON = "css=#upload-submit-btn"
    PROFILE_AVATAR = "css=#profile-avatar-img"

    # Security Section
    SECURITY_QUESTION_DROPDOWN = "css=#security-question"
    SECURITY_ANSWER_INPUT = "css=#security-answer"
    SECURITY_SAVE_BUTTON = "css=#save-security-btn"

    # Status / Alerts
    PROFILE_SUCCESS_ALERT = "css=.alert.alert-success"
    EMAIL_VERIFICATION_STATUS = "css=#email-status-text"
    VERIFY_EMAIL_BUTTON = "css=#verify-email-btn"
    OTP_INPUT = "css=#otp-code"
    OTP_SUBMIT_BUTTON = "css=#otp-submit-btn"

    def __init__(self, driver):
        super().__init__(driver)

    @property
    def first_name_field(self) -> Input:
        return Input(self.driver, self.FIRST_NAME_INPUT)

    @property
    def last_name_field(self) -> Input:
        return Input(self.driver, self.LAST_NAME_INPUT)

    @property
    def phone_field(self) -> Input:
        return Input(self.driver, self.PHONE_INPUT)

    @property
    def bio_field(self) -> Input:
        return Input(self.driver, self.BIO_INPUT)

    @property
    def save_profile_button(self) -> Button:
        return Button(self.driver, self.SAVE_PROFILE_BUTTON)

    @property
    def old_password_field(self) -> Input:
        return Input(self.driver, self.OLD_PASSWORD_INPUT)

    @property
    def new_password_field(self) -> Input:
        return Input(self.driver, self.NEW_PASSWORD_INPUT)

    @property
    def confirm_password_field(self) -> Input:
        return Input(self.driver, self.CONFIRM_PASSWORD_INPUT)

    @property
    def change_password_button(self) -> Button:
        return Button(self.driver, self.CHANGE_PASSWORD_BUTTON)

    @property
    def security_dropdown(self) -> Dropdown:
        return Dropdown(self.driver, self.SECURITY_QUESTION_DROPDOWN)

    @property
    def security_answer_field(self) -> Input:
        return Input(self.driver, self.SECURITY_ANSWER_INPUT)

    @property
    def security_save_button(self) -> Button:
        return Button(self.driver, self.SECURITY_SAVE_BUTTON)

    @property
    def verify_email_button(self) -> Button:
        return Button(self.driver, self.VERIFY_EMAIL_BUTTON)

    @property
    def otp_field(self) -> Input:
        return Input(self.driver, self.OTP_INPUT)

    @property
    def otp_submit_button(self) -> Button:
        return Button(self.driver, self.OTP_SUBMIT_BUTTON)

    def update_profile_details(self, first_name: str, last_name: str, phone: str, bio: str) -> None:
        """Edits generic profile information fields and saves."""
        self.first_name_field.set_text(first_name)
        self.last_name_field.set_text(last_name)
        self.phone_field.set_text(phone)
        self.bio_field.set_text(bio)
        self.save_profile_button.click()

    def change_password(self, old_pass: str, new_pass: str) -> None:
        """Performs password change actions."""
        self.old_password_field.set_text(old_pass)
        self.new_password_field.set_text(new_pass)
        self.confirm_password_field.set_text(new_pass)
        self.change_password_button.click()

    def upload_profile_picture(self, file_path: str) -> None:
        """Uploads a profile image file using input fields."""
        if self.driver.parse_locator(self.PICTURE_FILE_INPUT)[0] == "css":
            pw_loc = self.driver.parse_locator(self.PICTURE_FILE_INPUT)[1]
        else:
            pw_loc = self.PICTURE_FILE_INPUT
        
        # Selenium vs Playwright dynamic file upload
        from core.base.driver_factory import SeleniumAdapter, PlaywrightAdapter
        if isinstance(self.driver, SeleniumAdapter):
            el = self.driver.wait_for_selector(self.PICTURE_FILE_INPUT)
            el.send_keys(file_path)
        elif isinstance(self.driver, PlaywrightAdapter):
            locator_str = self.driver._get_pw_locator(self.PICTURE_FILE_INPUT)
            self.driver.page.set_input_files(locator_str, file_path)
            
        self.click(self.UPLOAD_SUBMIT_BUTTON)

    def update_security_questions(self, question: str, answer: str) -> None:
        """Saves custom security answers for user profile account recovery."""
        self.security_dropdown.select_by_visible_text(question)
        self.security_answer_field.set_text(answer)
        self.security_save_button.click()

    def trigger_email_verification(self, otp_code: str) -> None:
        """Fills verification dialog OTP value to verify user inbox."""
        self.verify_email_button.click()
        self.otp_field.set_text(otp_code)
        self.otp_submit_button.click()

    def get_success_message(self) -> str:
        """Gets profile modification success message banner."""
        return self.get_element_text(self.PROFILE_SUCCESS_ALERT)

    def get_email_verification_status(self) -> str:
        """Gets active verified status string (e.g. 'Verified', 'Unverified')."""
        return self.get_element_text(self.EMAIL_VERIFICATION_STATUS)
