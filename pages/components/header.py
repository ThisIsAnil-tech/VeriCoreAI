from core.base.base_page import BasePage
from core.elements.button import Button
from core.elements.input import Input

class Header(BasePage):
    """
    Header component shared across application pages.
    """
    # Locators
    LOGO = "css=.navbar-brand"
    PROFILE_DROPDOWN = "css=#profile-menu"
    LOGOUT_BTN = "css=#logout-link"
    GLOBAL_SEARCH_INPUT = "css=#global-search"

    @property
    def profile_dropdown(self) -> Button:
        return Button(self.driver, self.PROFILE_DROPDOWN)

    @property
    def logout_btn(self) -> Button:
        return Button(self.driver, self.LOGOUT_BTN)

    @property
    def search_input(self) -> Input:
        return Input(self.driver, self.GLOBAL_SEARCH_INPUT)

    def logout(self) -> None:
        self.profile_dropdown.click()
        self.logout_btn.click()
