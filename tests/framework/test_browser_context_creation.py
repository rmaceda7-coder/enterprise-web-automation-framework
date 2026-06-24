from playwright.sync_api import BrowserContext


def test_browser_context_can_create_page(browser_context: BrowserContext) -> None:
    page = browser_context.new_page()

    page.goto("/")

    assert page.title() == "Google"