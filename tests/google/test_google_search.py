from playwright.sync_api import BrowserContext

from core.assertions.page_assertions import PageAssertions
from flows.google.google_search_flow import GoogleSearchFlow


def test_user_can_search_in_google(
    browser_context: BrowserContext,
) -> None:

    google_search_flow = GoogleSearchFlow(browser_context)

    google_search_flow.search_for("Playwright Python")

    PageAssertions.assert_url_contains(
        google_search_flow.page,
        "playwright",

    )   