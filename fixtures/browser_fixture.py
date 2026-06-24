from collections.abc import Generator

import pytest
from playwright.sync_api import BrowserContext

from core.browser.browser_manager import BrowserManager


@pytest.fixture(scope="function")
def browser_context() -> Generator[BrowserContext, None, None]:
    manager = BrowserManager()

    manager.start()

    context = manager.create_context()

    yield context

    context.close()

    manager.stop()