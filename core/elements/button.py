from typing import Optional
from core.base.driver_factory import DriverAdapter
from core.utils.logger import log

class Button:
    """
    Modular control representing a Clickable Button element.
    """
    def __init__(self, driver: DriverAdapter, locator: str):
        self.driver = driver
        self.locator = locator

    def click(self, timeout: Optional[int] = None) -> None:
        """Clicks the button."""
        log.info(f"Clicking button: {self.locator}")
        self.driver.click(self.locator, timeout)

    def is_visible(self, timeout: Optional[int] = None) -> bool:
        """Checks if button is visible."""
        return self.driver.is_visible(self.locator, timeout)

    def is_enabled(self) -> bool:
        """Checks if button is enabled using JavaScript executor wrapper."""
        # Query active DOM state
        val = self.driver.execute_script(
            "return !arguments[0].hasAttribute('disabled') && !arguments[0].disabled;", 
            self.driver.wait_for_selector(self.locator)
        )
        return bool(val)
