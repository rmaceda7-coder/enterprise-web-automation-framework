
from playwright.sync_api import Locator


class BaseComponent:
    def __init__(self, locator: Locator) -> None:
        self._locator = locator

    def click(self) -> None:
        self._locator.click()

    def fill(self, value: str) -> None:
        self._locator.fill(value)

    def text_content(self) -> str | None:
        return self._locator.text_content()

    def is_visible(self) -> bool:
        return self._locator.is_visible()