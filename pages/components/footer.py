from core.base.base_page import BasePage

class Footer(BasePage):
    """
    Footer component containing footer links and copyright info.
    """
    # Locators
    COPYRIGHT_TEXT = "css=.footer-copyright"
    PRIVACY_POLICY = "css=#privacy-policy"
    TERMS_OF_SERVICE = "css=#terms-of-service"

    def get_copyright_text(self) -> str:
        return self.get_element_text(self.COPYRIGHT_TEXT)

    def click_privacy_policy(self) -> None:
        self.click(self.PRIVACY_POLICY)
