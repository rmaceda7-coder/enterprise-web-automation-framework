from playwright.sync_api import Page

from components.input_component import InputComponent
from pages.base_page import BasePage


class GoogleHomePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.search_input = InputComponent(
            page.locator("textarea[name='q']")
        )

    def search(self, search_term: str) -> None:
        self.search_input.enter_text(search_term)

        self.search_input.press_enter()

        self.wait_until_loaded()