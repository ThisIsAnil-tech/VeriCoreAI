from typing import Optional
from core.base.driver_factory import DriverAdapter
from core.utils.logger import log

class Input:
    """
    Modular control representing an Input field element.
    """
    def __init__(self, driver: DriverAdapter, locator: str):
        self.driver = driver
        self.locator = locator

    def set_text(self, text: str, timeout: Optional[int] = None) -> None:
        """Clears and types text into the field."""
        log.info(f"Setting text '{text}' on input field: {self.locator}")
        self.driver.type(self.locator, text, timeout)

    def get_value(self) -> str:
        """Retrieves active text content/value from the field."""
        # Query value attribute
        return str(self.driver.execute_script(
            "return arguments[0].value;", 
            self.driver.wait_for_selector(self.locator)
        ))

    def clear(self) -> None:
        """Clears content in input field."""
        log.info(f"Clearing input field: {self.locator}")
        self.driver.type(self.locator, "")

    def get_placeholder(self) -> str:
        """Retrieves input placeholder text."""
        return str(self.driver.execute_script(
            "return arguments[0].getAttribute('placeholder') || '';", 
            self.driver.wait_for_selector(self.locator)
        ))
