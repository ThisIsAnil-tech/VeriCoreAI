from core.base.base_page import BasePage
from core.elements.button import Button
from pages.components.header import Header
from pages.components.sidebar import Sidebar
from pages.components.footer import Footer

class DashboardPage(BasePage):
    """
    Dashboard Page POM.
    Contains accessors to global components and methods to validate metrics,
    charts, filters, and exports.
    """
    # Locators
    METRIC_CARD_TOTAL_USERS = "css=#total-users-card"
    METRIC_CARD_REVENUE = "css=#revenue-card"
    METRIC_VALUE_TOTAL_USERS = "css=#total-users-value"
    METRIC_VALUE_REVENUE = "css=#revenue-value"
    ANALYTICS_CHART = "css=#analytics-chart"
    DATE_FILTER_DROPDOWN = "css=#dashboard-date-filter"
    EXPORT_DATA_BUTTON = "css=#export-data-btn"
    SUCCESS_NOTIFICATION = "css=.notification.success"

    def __init__(self, driver):
        super().__init__(driver)
        self.header = Header(driver)
        self.sidebar = Sidebar(driver)
        self.footer = Footer(driver)

    @property
    def export_button(self) -> Button:
        return Button(self.driver, self.EXPORT_DATA_BUTTON)

    def is_dashboard_loaded(self) -> bool:
        """Verifies that all core dashboard elements are visible."""
        return (
            self.is_element_visible(self.METRIC_CARD_TOTAL_USERS) and
            self.is_element_visible(self.METRIC_CARD_REVENUE) and
            self.is_element_visible(self.ANALYTICS_CHART)
        )

    def get_total_users(self) -> str:
        """Gets the total user metric value."""
        return self.get_element_text(self.METRIC_VALUE_TOTAL_USERS)

    def get_revenue(self) -> str:
        """Gets the revenue metric value."""
        return self.get_element_text(self.METRIC_VALUE_REVENUE)

    def trigger_export(self) -> None:
        """Triggers data export action."""
        self.export_button.click()

    def get_notification_message(self) -> str:
        """Gets notification banner message."""
        return self.get_element_text(self.SUCCESS_NOTIFICATION)
