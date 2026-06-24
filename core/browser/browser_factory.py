from playwright.sync_api import Browser, Playwright

from core.browser.browser_types import BrowserType


class BrowserFactory:
    @staticmethod
    def create_browser(
        playwright: Playwright,
        browser_type: BrowserType,
        headless: bool,
        slow_mo: int,
    ) -> Browser:
        browser_launcher = {
            BrowserType.CHROMIUM: playwright.chromium,
            BrowserType.FIREFOX: playwright.firefox,
            BrowserType.WEBKIT: playwright.webkit,
        }[browser_type]

        return browser_launcher.launch(
            headless=headless,
            slow_mo=slow_mo,
        )