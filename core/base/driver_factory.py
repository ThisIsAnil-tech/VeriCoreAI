import os
from abc import ABC, abstractmethod
from typing import Any, Dict, Optional, Tuple
from core.utils.logger import log

# Selenium Imports
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager

# Playwright Imports (loaded dynamically to avoid hard crash if not installed)
try:
    from playwright.sync_api import sync_playwright, Browser as PWBrowser, Page as PWPage, BrowserContext as PWContext
except ImportError:
    PWBrowser, PWPage, PWContext = Any, Any, Any


class DriverAdapter(ABC):
    """
    Unified abstract interface for UI interactions.
    Bridges difference between Selenium WebDriver and Playwright Page.
    """
    @abstractmethod
    def navigate(self, url: str) -> None:
        pass

    @abstractmethod
    def click(self, locator: str, timeout: Optional[int] = None) -> None:
        pass

    @abstractmethod
    def type(self, locator: str, text: str, timeout: Optional[int] = None) -> None:
        pass

    @abstractmethod
    def get_text(self, locator: str, timeout: Optional[int] = None) -> str:
        pass

    @abstractmethod
    def is_visible(self, locator: str, timeout: Optional[int] = None) -> bool:
        pass

    @abstractmethod
    def wait_for_selector(self, locator: str, timeout: Optional[int] = None) -> Any:
        pass

    @abstractmethod
    def execute_script(self, script: str, *args) -> Any:
        pass

    @abstractmethod
    def get_title(self) -> str:
        pass

    @abstractmethod
    def get_url(self) -> str:
        pass

    @abstractmethod
    def take_screenshot(self, file_path: str) -> None:
        pass

    @abstractmethod
    def close(self) -> None:
        pass

    def parse_locator(self, locator: str) -> Tuple[str, str]:
        """Parses custom locator string into strategy and selector."""
        if locator.startswith("xpath=") or locator.startswith("//") or locator.startswith("(//"):
            val = locator[6:] if locator.startswith("xpath=") else locator
            return "xpath", val
        elif locator.startswith("css="):
            return "css", locator[4:]
        elif locator.startswith("id="):
            return "id", locator[3:]
        elif locator.startswith("name="):
            return "name", locator[5:]
        elif locator.startswith("text="):
            return "text", locator[5:]
        else:
            return "css", locator


class SeleniumAdapter(DriverAdapter):
    """
    DriverAdapter implementation for Selenium WebDriver.
    """
    def __init__(self, driver: webdriver.Remote, default_timeout: int = 10):
        self.driver = driver
        self.default_timeout = default_timeout

    def _get_by(self, strategy: str, selector: str) -> Tuple[By, str]:
        if strategy == "xpath":
            return By.XPATH, selector
        elif strategy == "id":
            return By.ID, selector
        elif strategy == "name":
            return By.NAME, selector
        elif strategy == "text":
            return By.XPATH, f"//*[text()='{selector}']"
        else:
            return By.CSS_SELECTOR, selector

    def wait_for_selector(self, locator: str, timeout: Optional[int] = None) -> Any:
        t = timeout if timeout is not None else self.default_timeout
        strategy, selector = self.parse_locator(locator)
        by, val = self._get_by(strategy, selector)
        log.debug(f"Selenium waiting for element {locator} for {t}s")
        return WebDriverWait(self.driver, t).until(
            EC.presence_of_element_located((by, val))
        )

    def wait_for_clickable(self, locator: str, timeout: Optional[int] = None) -> Any:
        t = timeout if timeout is not None else self.default_timeout
        strategy, selector = self.parse_locator(locator)
        by, val = self._get_by(strategy, selector)
        return WebDriverWait(self.driver, t).until(
            EC.element_to_be_clickable((by, val))
        )

    def navigate(self, url: str) -> None:
        log.info(f"Selenium navigating to: {url}")
        self.driver.get(url)

    def click(self, locator: str, timeout: Optional[int] = None) -> None:
        log.info(f"Selenium clicking element: {locator}")
        el = self.wait_for_clickable(locator, timeout)
        el.click()

    def type(self, locator: str, text: str, timeout: Optional[int] = None) -> None:
        log.info(f"Selenium typing '{text}' into: {locator}")
        el = self.wait_for_selector(locator, timeout)
        el.clear()
        el.send_keys(text)

    def get_text(self, locator: str, timeout: Optional[int] = None) -> str:
        el = self.wait_for_selector(locator, timeout)
        text = el.text
        log.debug(f"Selenium read text '{text}' from {locator}")
        return text

    def is_visible(self, locator: str, timeout: Optional[int] = None) -> bool:
        t = timeout if timeout is not None else 2
        strategy, selector = self.parse_locator(locator)
        by, val = self._get_by(strategy, selector)
        try:
            WebDriverWait(self.driver, t).until(
                EC.visibility_of_element_located((by, val))
            )
            return True
        except Exception:
            return False

    def execute_script(self, script: str, *args) -> Any:
        # Convert any element adapter args back to selenium elements
        resolved_args = [arg.driver if hasattr(arg, 'driver') else arg for arg in args]
        return self.driver.execute_script(script, *resolved_args)

    def get_title(self) -> str:
        return self.driver.title

    def get_url(self) -> str:
        return self.driver.current_url

    def take_screenshot(self, file_path: str) -> None:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        self.driver.save_screenshot(file_path)
        log.info(f"Saved Selenium screenshot: {file_path}")

    def close(self) -> None:
        log.info("Closing Selenium driver")
        self.driver.quit()


class PlaywrightAdapter(DriverAdapter):
    """
    DriverAdapter implementation for Playwright.
    """
    def __init__(self, page: PWPage, playwright_context: PWContext, playwright_instance: Any, default_timeout: int = 10):
        self.page = page
        self.context = playwright_context
        self.playwright = playwright_instance
        self.default_timeout = default_timeout * 1000  # Playwright uses milliseconds

    def _get_pw_locator(self, locator: str) -> str:
        strategy, selector = self.parse_locator(locator)
        if strategy == "xpath":
            return f"xpath={selector}"
        elif strategy == "id":
            return f"id={selector}"
        elif strategy == "name":
            return f"css=[name='{selector}']"
        elif strategy == "text":
            return f"text={selector}"
        else:
            return selector

    def wait_for_selector(self, locator: str, timeout: Optional[int] = None) -> Any:
        t = timeout * 1000 if timeout is not None else self.default_timeout
        pw_loc = self._get_pw_locator(locator)
        log.debug(f"Playwright waiting for element {locator} for {t}ms")
        self.page.wait_for_selector(pw_loc, timeout=t)
        return self.page.locator(pw_loc)

    def navigate(self, url: str) -> None:
        log.info(f"Playwright navigating to: {url}")
        self.page.goto(url)

    def click(self, locator: str, timeout: Optional[int] = None) -> None:
        log.info(f"Playwright clicking element: {locator}")
        t = timeout * 1000 if timeout is not None else self.default_timeout
        pw_loc = self._get_pw_locator(locator)
        self.page.click(pw_loc, timeout=t)

    def type(self, locator: str, text: str, timeout: Optional[int] = None) -> None:
        log.info(f"Playwright typing '{text}' into: {locator}")
        t = timeout * 1000 if timeout is not None else self.default_timeout
        pw_loc = self._get_pw_locator(locator)
        self.page.fill(pw_loc, "", timeout=t) # clear
        self.page.type(pw_loc, text, timeout=t)

    def get_text(self, locator: str, timeout: Optional[int] = None) -> str:
        t = timeout * 1000 if timeout is not None else self.default_timeout
        pw_loc = self._get_pw_locator(locator)
        self.page.wait_for_selector(pw_loc, timeout=t)
        text = self.page.locator(pw_loc).first.text_content() or ""
        log.debug(f"Playwright read text '{text}' from {locator}")
        return text.strip()

    def is_visible(self, locator: str, timeout: Optional[int] = None) -> bool:
        t = timeout * 1000 if timeout is not None else 2000
        pw_loc = self._get_pw_locator(locator)
        try:
            self.page.wait_for_selector(pw_loc, state="visible", timeout=t)
            return True
        except Exception:
            return False

    def execute_script(self, script: str, *args) -> Any:
        return self.page.evaluate(script, args)

    def get_title(self) -> str:
        return self.page.title()

    def get_url(self) -> str:
        return self.page.url

    def take_screenshot(self, file_path: str) -> None:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        self.page.screenshot(path=file_path)
        log.info(f"Saved Playwright screenshot: {file_path}")

    def close(self) -> None:
        log.info("Closing Playwright page, context and engine")
        self.page.close()
        self.context.close()
        self.playwright.stop()


class DriverFactory:
    """
    Factory to spin up Selenium or Playwright browser drivers based on config.
    """
    @staticmethod
    def create_driver(
        driver_type: str,
        browser_name: str,
        headless: bool = False,
        timeout: int = 10,
        grid_url: Optional[str] = None,
        browser_config: Optional[Dict[str, Any]] = None
    ) -> DriverAdapter:
        """
        Creates, configures and wraps a web driver instance.
        """
        driver_type = driver_type.lower()
        browser_name = browser_name.lower()
        browser_config = browser_config or {}

        width = browser_config.get("window_size", {}).get("width", 1920)
        height = browser_config.get("window_size", {}).get("height", 1080)
        args = browser_config.get("arguments", [])
        prefs = browser_config.get("preferences", {})

        if driver_type == "selenium":
            return DriverFactory._init_selenium(browser_name, headless, timeout, grid_url, width, height, args, prefs)
        elif driver_type == "playwright":
            return DriverFactory._init_playwright(browser_name, headless, timeout, width, height)
        else:
            raise ValueError(f"Unsupported driver type: {driver_type}")

    @staticmethod
    def _init_selenium(
        browser_name: str,
        headless: bool,
        timeout: int,
        grid_url: Optional[str],
        width: int,
        height: int,
        args: list,
        prefs: dict
    ) -> SeleniumAdapter:
        log.info(f"Initializing Selenium: Browser={browser_name}, Headless={headless}, Grid={grid_url}")
        
        # Determine options based on browser
        if browser_name == "chrome":
            options = webdriver.ChromeOptions()
            for arg in args:
                options.add_argument(arg)
            if headless:
                options.add_argument("--headless=new")
            options.add_experimental_option("prefs", prefs)
            
            if grid_url:
                driver = webdriver.Remote(command_executor=grid_url, options=options)
            else:
                service = ChromeService(ChromeDriverManager().install())
                driver = webdriver.Chrome(service=service, options=options)

        elif browser_name == "firefox":
            options = webdriver.FirefoxOptions()
            for arg in args:
                options.add_argument(arg)
            if headless:
                options.add_argument("-headless")
            for key, val in prefs.items():
                options.set_preference(key, val)
                
            if grid_url:
                driver = webdriver.Remote(command_executor=grid_url, options=options)
            else:
                service = FirefoxService(GeckoDriverManager().install())
                driver = webdriver.Firefox(service=service, options=options)

        elif browser_name in ["edge", "microsoftedge"]:
            options = webdriver.EdgeOptions()
            for arg in args:
                options.add_argument(arg)
            if headless:
                options.add_argument("--headless=new")
            # Set prefs if needed via options
            if grid_url:
                driver = webdriver.Remote(command_executor=grid_url, options=options)
            else:
                service = EdgeService(EdgeChromiumDriverManager().install())
                driver = webdriver.Edge(service=service, options=options)
        else:
            raise ValueError(f"Unsupported Selenium browser: {browser_name}")

        driver.set_window_size(width, height)
        driver.implicitly_wait(1.0) # minimal implicit wait, using explicit waits everywhere
        return SeleniumAdapter(driver, default_timeout=timeout)

    @staticmethod
    def _init_playwright(
        browser_name: str,
        headless: bool,
        timeout: int,
        width: int,
        height: int
    ) -> PlaywrightAdapter:
        log.info(f"Initializing Playwright: Browser={browser_name}, Headless={headless}")
        
        playwright_instance = sync_playwright().start()
        
        # Map browser name
        if browser_name == "chrome":
            pw_browser_type = playwright_instance.chromium
        elif browser_name == "firefox":
            pw_browser_type = playwright_instance.firefox
        elif browser_name in ["edge", "microsoftedge"]:
            pw_browser_type = playwright_instance.chromium # Playwright uses chromium engine for edge
        else:
            playwright_instance.stop()
            raise ValueError(f"Unsupported Playwright browser: {browser_name}")

        launch_args = []
        if browser_name in ["edge", "microsoftedge"]:
            # Playwright can boot channel MSEdge
            browser = pw_browser_type.launch(headless=headless, channel="msedge")
        else:
            browser = pw_browser_type.launch(headless=headless)

        context = browser.new_context(
            viewport={"width": width, "height": height}
        )
        page = context.new_page()
        
        return PlaywrightAdapter(page, context, playwright_instance, default_timeout=timeout)
