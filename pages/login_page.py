from typing import Dict, Any, Optional
from core.base.base_page import BasePage
from core.elements.button import Button
from core.elements.input import Input

class LoginPage(BasePage):
    """
    Login Page POM.
    Supports authenticating user and validating page error and success states.
    Targets standard elements like those found on the-internet login sandbox.
    """
    # Locators
    USERNAME_INPUT = "css=#username"
    PASSWORD_INPUT = "css=#password"
    LOGIN_BUTTON = "css=button[type='submit']"
    REMEMBER_ME_CHECKBOX = "css=#remember-me"
    FORGOT_PASSWORD_LINK = "css=#forgot-password"
    FLASH_ALERT = "css=#flash"

    def __init__(self, driver):
        super().__init__(driver)

    @property
    def username_field(self) -> Input:
        return Input(self.driver, self.USERNAME_INPUT)

    @property
    def password_field(self) -> Input:
        return Input(self.driver, self.PASSWORD_INPUT)

    @property
    def login_button(self) -> Button:
        return Button(self.driver, self.LOGIN_BUTTON)

    @property
    def remember_me_box(self) -> Button:
        return Button(self.driver, self.REMEMBER_ME_CHECKBOX)

    def navigate_to(self, base_url: str) -> None:
        """Navigates to the login page."""
        self.open(f"{base_url.rstrip('/')}/login")

    def login(self, username: str, password: str, remember_me: bool = False) -> None:
        """Performs authentication workflow."""
        self.username_field.set_text(username)
        self.password_field.set_text(password)
        if remember_me and self.is_element_visible(self.REMEMBER_ME_CHECKBOX, timeout=1):
            self.remember_me_box.click()
        self.login_button.click()

    def get_flash_message(self) -> str:
        """Retrieves success or error alert text."""
        return self.get_element_text(self.FLASH_ALERT)

    def is_flash_message_present(self) -> bool:
        """Checks if a flash alert exists on the screen."""
        return self.is_element_visible(self.FLASH_ALERT, timeout=3)
