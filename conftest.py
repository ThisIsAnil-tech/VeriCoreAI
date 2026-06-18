import os
import sys
import uuid
import pytest
from datetime import datetime
from dotenv import load_dotenv

from core.utils.logger import log
from core.utils.data_loader import DataLoader
from core.base.driver_factory import DriverFactory, DriverAdapter

# Load environment variables from .env if it exists
load_dotenv()

# Add root folder to python path to avoid resolution errors
sys.path.append(os.path.dirname(os.path.abspath(__file__)))


def pytest_addoption(parser):
    """
    Registers custom command-line options for running tests.
    """
    parser.addoption(
        "--driver-type",
        action="store",
        default=None,
        help="Automation engine: 'selenium' or 'playwright'"
    )
    parser.addoption(
        "--browser",
        action="store",
        default=None,
        help="Target browser: 'chrome', 'firefox', or 'edge'"
    )
    parser.addoption(
        "--env",
        action="store",
        default=None,
        help="Target environment: 'dev', 'staging', or 'production'"
    )
    parser.addoption(
        "--headless",
        action="store",
        default=None,
        help="Run browser in headless mode: 'true' or 'false'"
    )


@pytest.fixture(scope="session")
def get_global_config() -> dict:
    """Reads the base configuration from config.yaml."""
    config_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "config", "config.yaml"))
    return DataLoader.load_yaml(config_path)


@pytest.fixture(scope="session")
def get_env_config(request, get_global_config) -> dict:
    """Loads environment-specific variables, prioritizing CLI options and env vars."""
    # Determine active environment
    env_name = request.config.getoption("--env") or os.getenv("ENV") or get_global_config.get("default", {}).get("env", "dev")
    log.info(f"Setting up environment variables for environment: {env_name}")
    
    env_file = os.path.abspath(os.path.join(os.path.dirname(__file__), "config", "environments", f"{env_name}.yaml"))
    env_data = DataLoader.load_yaml(env_file)
    
    # Allow override via environment variables
    for key in env_data.keys():
        env_key = f"APP_{key.upper()}"
        if os.getenv(env_key):
            env_data[key] = os.getenv(env_key)
            
    return env_data


@pytest.fixture(scope="session")
def get_browser_config(request, get_global_config) -> dict:
    """Loads browser-specific capabilities config."""
    browser_name = request.config.getoption("--browser") or os.getenv("BROWSER") or get_global_config.get("default", {}).get("browser", "chrome")
    browser_file = os.path.abspath(os.path.join(os.path.dirname(__file__), "config", "browsers", f"{browser_name}.yaml"))
    return DataLoader.load_yaml(browser_file)


@pytest.fixture(scope="function")
def init_driver(request, get_global_config, get_browser_config) -> DriverAdapter:
    """
    Spins up and tear-downs the configured driver (Selenium/Playwright) for each test.
    """
    # 1. Parse CLI options, env vars, or fall back to config defaults
    cli_driver = request.config.getoption("--driver-type")
    env_driver = os.getenv("DRIVER_TYPE")
    driver_type = cli_driver or env_driver or get_global_config.get("default", {}).get("driver_type", "selenium")

    cli_browser = request.config.getoption("--browser")
    env_browser = os.getenv("BROWSER")
    browser_name = cli_browser or env_browser or get_global_config.get("default", {}).get("browser", "chrome")

    cli_headless = request.config.getoption("--headless")
    env_headless = os.getenv("HEADLESS")
    headless_str = cli_headless or env_headless or str(get_global_config.get("default", {}).get("headless", False))
    headless = headless_str.lower() in ("true", "1", "yes")

    timeout = int(get_global_config.get("default", {}).get("timeout", 10))
    grid_url = os.getenv("SELENIUM_GRID_URL") or None

    log.info(f"Creating Driver: Type={driver_type}, Browser={browser_name}, Headless={headless}")
    
    # 2. Build driver instance
    driver_adapter = DriverFactory.create_driver(
        driver_type=driver_type,
        browser_name=browser_name,
        headless=headless,
        timeout=timeout,
        grid_url=grid_url,
        browser_config=get_browser_config
    )
    
    # Pass driver adapter instance to requesting class (if class-based test)
    if request.cls is not None:
        request.cls.driver = driver_adapter

    yield driver_adapter
    
    # 3. Teardown driver
    log.info("Tearing down Driver instance")
    driver_adapter.close()


# Report screenshot hooks
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Captures screenshot on failure and attaches it to Allure / HTML report.
    """
    outcome = yield
    rep = outcome.get_result()
    
    # check if test failed in setup, call or teardown stage
    if rep.when == "call" and rep.failed:
        try:
            # Check if driver is available in the test class / fixture
            if "init_driver" in item.fixturenames:
                driver_adapter = item.funcargs.get("init_driver")
            elif hasattr(item.instance, "driver"):
                driver_adapter = getattr(item.instance, "driver")
            else:
                driver_adapter = None

            if driver_adapter:
                # Capture screenshot
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                scr_name = f"fail_{item.name}_{timestamp}.png"
                scr_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
                os.makedirs(scr_dir, exist_ok=True)
                scr_path = os.path.join(scr_dir, scr_name)
                
                driver_adapter.take_screenshot(scr_path)
                log.error(f"Test '{item.name}' failed. Captured screenshot at: {scr_path}")
                
                # Attach to allure report if module is present
                try:
                    import allure
                    with open(scr_path, "rb") as f:
                        allure.attach(
                            f.read(),
                            name=f"Failure_{item.name}",
                            attachment_type=allure.attachment_type.PNG
                        )
                except ImportError:
                    pass
                
                # Attach to pytest-html report
                html = getattr(item, "extra", [])
                # Add link/embed inside pytest-html
                try:
                    import pytest_html
                    # Resolve relative path for HTML report inclusion
                    relative_path = os.path.relpath(scr_path, os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports", "html-reports"))
                    # Create html embed script
                    html_embed = f'<div><img src="{relative_path}" alt="screenshot" style="width:304px;height:228px;" ' \
                                 f'onclick="window.open(this.src)" align="right"/></div>'
                    html.append(pytest_html.extras.html(html_embed))
                    item.extra = html
                except Exception as e:
                    log.warning(f"Could not attach screenshot to html report extra: {e}")
        except Exception as ex:
            log.warning(f"Failed to capture failure screenshot: {ex}")


@pytest.fixture(scope="session", autouse=True)
def run_mock_server():
    """Starts and stops mock local HTTP server for test validation."""
    from tests.mock_server import start_mock_server, stop_mock_server
    start_mock_server()
    yield
    stop_mock_server()
