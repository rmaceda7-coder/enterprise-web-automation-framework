from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page) -> None:
        self._page = page

    def open(self, path: str = "/") -> None:
        self._page.goto(path)

    def get_title(self) -> str:
        return self._page.title()

    def wait_until_loaded(self) -> None:
        self._page.wait_for_load_state("networkidle")