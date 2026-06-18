from core.base.base_page import BasePage
from core.elements.button import Button

class Sidebar(BasePage):
    """
    Sidebar component providing navigation across the dashboard.
    """
    # Locators
    DASHBOARD_LINK = "css=#nav-dashboard"
    PROFILE_LINK = "css=#nav-profile"
    SEARCH_LINK = "css=#nav-search"
    SETTINGS_LINK = "css=#nav-settings"

    @property
    def dashboard_link(self) -> Button:
        return Button(self.driver, self.DASHBOARD_LINK)

    @property
    def profile_link(self) -> Button:
        return Button(self.driver, self.PROFILE_LINK)

    @property
    def search_link(self) -> Button:
        return Button(self.driver, self.SEARCH_LINK)

    def navigate_to_dashboard(self) -> None:
        self.dashboard_link.click()

    def navigate_to_profile(self) -> None:
        self.profile_link.click()

    def navigate_to_search(self) -> None:
        self.search_link.click()
