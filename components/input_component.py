from playwright.sync_api import Locator

from components.base_component import BaseComponent


class InputComponent(BaseComponent):
    def __init__(self, locator: Locator) -> None:
        super().__init__(locator)

    def enter_text(self, value: str) -> None:
        self.fill(value)

    def press_enter(self) -> None:
        self._locator.press("Enter")