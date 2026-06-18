from typing import List
from core.base.base_page import BasePage
from core.elements.button import Button
from core.elements.input import Input
from core.elements.dropdown import Dropdown

class SearchPage(BasePage):
    """
    Search Page POM.
    Exposes input boxes, search buttons, result parsers, sorting and filtering options.
    """
    # Locators
    SEARCH_INPUT = "css=#search-keyword"
    SEARCH_BUTTON = "css=#search-submit"
    SORT_DROPDOWN = "css=#search-sort"
    CATEGORY_FILTER_CHECKBOX = "css=#filter-category-electronics"
    SEARCH_RESULT_ITEM = "css=.search-result-item"
    NO_RESULTS_MESSAGE = "css=.no-results-alert"
    NEXT_PAGE_BUTTON = "css=#pagination-next"
    CURRENT_PAGE_NUMBER = "css=.current-page"

    def __init__(self, driver):
        super().__init__(driver)

    @property
    def search_box(self) -> Input:
        return Input(self.driver, self.SEARCH_INPUT)

    @property
    def search_button(self) -> Button:
        return Button(self.driver, self.SEARCH_BUTTON)

    @property
    def sort_dropdown(self) -> Dropdown:
        return Dropdown(self.driver, self.SORT_DROPDOWN)

    @property
    def category_filter(self) -> Button:
        return Button(self.driver, self.CATEGORY_FILTER_CHECKBOX)

    def execute_search(self, term: str) -> None:
        """Clears, enters term, and submits search."""
        self.search_box.set_text(term)
        self.search_button.click()

    def apply_filters(self, sort_by: str, category: bool = False) -> None:
        """Applies sorting dropdown and category filters."""
        if sort_by:
            self.sort_dropdown.select_by_visible_text(sort_by)
        if category:
            self.category_filter.click()

    def get_search_results_count(self) -> int:
        """Counts search results matching result items."""
        # Check if no results message is visible first
        if self.is_element_visible(self.NO_RESULTS_MESSAGE, timeout=1):
            return 0
        
        # Count elements dynamically using Javascript
        count = self.execute_js(
            "return document.querySelectorAll(arguments[0]).length;", 
            self.driver.parse_locator(self.SEARCH_RESULT_ITEM)[1]
        )
        return int(count)

    def get_results_list(self) -> List[str]:
        """Retrieves list of text titles from search results."""
        results = self.execute_js(
            "return Array.from(document.querySelectorAll(arguments[0])).map(el => el.textContent);",
            self.driver.parse_locator(self.SEARCH_RESULT_ITEM)[1]
        )
        return [str(r).strip() for r in results]

    def has_no_results_alert(self) -> bool:
        """Checks visibility of empty search state banner."""
        return self.is_element_visible(self.NO_RESULTS_MESSAGE)

    def next_page(self) -> None:
        """Navigates to next page of results."""
        self.click(self.NEXT_PAGE_BUTTON)

    def get_current_page_number(self) -> str:
        """Retrieves the text indicating the active page."""
        return self.get_element_text(self.CURRENT_PAGE_NUMBER)
