from playwright.sync_api import BrowserContext, Page

from pages.google.google_home_page import GoogleHomePage


class GoogleSearchFlow:
    def __init__(self, browser_context: BrowserContext) -> None:
        self._page = browser_context.new_page()
        self._google_home_page = GoogleHomePage(self._page)

    @property
    def page(self) -> Page:
        return self._page

    def search_for(self, search_term: str) -> None:
        self._google_home_page.open()
        self._google_home_page.search(search_term)