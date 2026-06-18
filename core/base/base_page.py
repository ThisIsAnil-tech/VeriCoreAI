from typing import Any, Optional
from core.base.driver_factory import DriverAdapter
from core.utils.logger import log

class BasePage:
    """
    Base Page Object pattern implementation.
    Exposes unified UI action wrappers utilizing the DriverAdapter interface.
    """
    def __init__(self, driver: DriverAdapter):
        self.driver = driver

    def open(self, url: str) -> None:
        """Navigates to a specific URL."""
        log.info(f"Opening page URL: {url}")
        self.driver.navigate(url)

    def click(self, locator: str, timeout: Optional[int] = None) -> None:
        """Clicks an element defined by custom locator."""
        log.info(f"Clicking element: {locator}")
        self.driver.click(locator, timeout)

    def type_text(self, locator: str, text: str, timeout: Optional[int] = None) -> None:
        """Clears and types text into an input field."""
        log.info(f"Typing '{text}' into: {locator}")
        self.driver.type(locator, text, timeout)

    def get_element_text(self, locator: str, timeout: Optional[int] = None) -> str:
        """Gets text content of an element."""
        text = self.driver.get_text(locator, timeout)
        log.debug(f"Retrieved text '{text}' from element: {locator}")
        return text

    def is_element_visible(self, locator: str, timeout: Optional[int] = None) -> bool:
        """Checks if an element is visible on page."""
        visible = self.driver.is_visible(locator, timeout)
        log.debug(f"Element {locator} visibility state: {visible}")
        return visible

    def execute_js(self, script: str, *args) -> Any:
        """Executes raw JavaScript script."""
        log.info(f"Executing JavaScript script")
        return self.driver.execute_script(script, *args)

    def get_page_title(self) -> str:
        """Gets active document title."""
        title = self.driver.get_title()
        log.debug(f"Current page title: {title}")
        return title

    def get_current_url(self) -> str:
        """Gets current page URL."""
        url = self.driver.get_url()
        log.debug(f"Current page URL: {url}")
        return url

    def save_page_screenshot(self, file_path: str) -> None:
        """Captures page screenshot to given location."""
        log.info(f"Saving screenshot to: {file_path}")
        self.driver.take_screenshot(file_path)

    def scroll_to_element(self, locator: str) -> None:
        """Scrolls element into viewport view using JavaScript executor wrapper."""
        log.info(f"Scrolling to element: {locator}")
        self.execute_js("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", self.driver.wait_for_selector(locator))
