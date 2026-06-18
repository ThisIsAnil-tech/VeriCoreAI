import time
from typing import Callable, Any, Optional
from core.base.driver_factory import DriverAdapter
from core.utils.logger import log

class WaitHelpers:
    """
    Exposes robust waiting utilities for elements (explicit, fluent, sleep wrapper).
    """
    def __init__(self, driver: DriverAdapter):
        self.driver = driver

    def wait_until(self, condition: Callable[[], bool], timeout: float = 10.0, poll_frequency: float = 0.5) -> bool:
        """
        Fluent wait wrapper. Polls a condition function until it returns True.
        """
        start_time = time.time()
        while time.time() - start_time < timeout:
            try:
                if condition():
                    return True
            except Exception:
                pass
            time.sleep(poll_frequency)
        log.warning(f"Wait condition timeout after {timeout} seconds")
        return False

    def wait_for_element_visible(self, locator: str, timeout: Optional[int] = None) -> bool:
        """Helper checking if element becomes visible."""
        return self.driver.is_visible(locator, timeout)

    def wait_for_element_invisible(self, locator: str, timeout: int = 10) -> bool:
        """Helper waiting for element to disappear from UI."""
        return self.wait_until(lambda: not self.driver.is_visible(locator, timeout=1), timeout=timeout)

    @staticmethod
    def static_sleep(seconds: float) -> None:
        """Wraps standard sleep for debugging purposes."""
        log.warning(f"Static sleep triggered for {seconds} seconds. Use with caution.")
        time.sleep(seconds)
