from typing import Optional, List
from core.base.driver_factory import DriverAdapter, SeleniumAdapter, PlaywrightAdapter
from core.utils.logger import log

class Dropdown:
    """
    Modular control representing a Select Dropdown element.
    """
    def __init__(self, driver: DriverAdapter, locator: str):
        self.driver = driver
        self.locator = locator

    def select_by_value(self, value: str) -> None:
        """Selects option in dropdown matching value."""
        log.info(f"Selecting dropdown value '{value}' for: {self.locator}")
        
        if isinstance(self.driver, SeleniumAdapter):
            from selenium.webdriver.support.ui import Select
            el = self.driver.wait_for_selector(self.locator)
            Select(el).select_by_value(value)
        elif isinstance(self.driver, PlaywrightAdapter):
            pw_loc = self.driver._get_pw_locator(self.locator)
            self.driver.page.select_option(pw_loc, value=value)
        else:
            # Fallback script selection
            self.driver.execute_script(
                "const select = arguments[0];"
                "select.value = arguments[1];"
                "select.dispatchEvent(new Event('change'));",
                self.driver.wait_for_selector(self.locator),
                value
            )

    def select_by_visible_text(self, text: str) -> None:
        """Selects option in dropdown matching visible text."""
        log.info(f"Selecting dropdown text '{text}' for: {self.locator}")
        
        if isinstance(self.driver, SeleniumAdapter):
            from selenium.webdriver.support.ui import Select
            el = self.driver.wait_for_selector(self.locator)
            Select(el).select_by_visible_text(text)
        elif isinstance(self.driver, PlaywrightAdapter):
            pw_loc = self.driver._get_pw_locator(self.locator)
            self.driver.page.select_option(pw_loc, label=text)
        else:
            # Fallback script selection by text search
            self.driver.execute_script(
                "const select = arguments[0];"
                "const textToFind = arguments[1];"
                "for(let i=0; i<select.options.length; i++) {"
                "  if(select.options[i].text === textToFind) {"
                "    select.selectedIndex = i;"
                "    select.dispatchEvent(new Event('change'));"
                "    break;"
                "  }"
                "}",
                self.driver.wait_for_selector(self.locator),
                text
            )

    def get_selected_text(self) -> str:
        """Returns visible text of currently selected option."""
        if isinstance(self.driver, SeleniumAdapter):
            from selenium.webdriver.support.ui import Select
            el = self.driver.wait_for_selector(self.locator)
            return str(Select(el).first_selected_option.text)
        else:
            val = self.driver.execute_script(
                "const select = arguments[0];"
                "return select.options[select.selectedIndex].text;",
                self.driver.wait_for_selector(self.locator)
            )
            return str(val).strip()

    def get_options(self) -> List[str]:
        """Returns all text options in dropdown."""
        val = self.driver.execute_script(
            "const select = arguments[0];"
            "return Array.from(select.options).map(o => o.text);",
            self.driver.wait_for_selector(self.locator)
        )
        return list(val)
