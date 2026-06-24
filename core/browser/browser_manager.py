from playwright.sync_api import Browser, BrowserContext, Playwright, sync_playwright

from core.browser.browser_factory import BrowserFactory
from core.config.settings import settings


class BrowserManager:
    def __init__(self) -> None:
        self._playwright: Playwright | None = None
        self._browser: Browser | None = None

    def start(self) -> None:
        self._playwright = sync_playwright().start()

        self._browser = BrowserFactory.create_browser(
            playwright=self._playwright,
            browser_type=settings.browser.type,
            headless=settings.browser.headless,
            slow_mo=settings.browser.slow_mo,
        )

    def create_context(self) -> BrowserContext:
        if self._browser is None:
            raise RuntimeError("Browser has not been started. Call start() first.")

        return self._browser.new_context(
            base_url=settings.execution.base_url,
            viewport={
                "width": settings.browser.viewport_width,
                "height": settings.browser.viewport_height,
            },
            locale=settings.localization.locale,
        )

    def stop(self) -> None:
        if self._browser is not None:
            self._browser.close()
            self._browser = None

        if self._playwright is not None:
            self._playwright.stop()
            self._playwright = None