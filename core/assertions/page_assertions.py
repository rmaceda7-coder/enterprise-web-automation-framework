from playwright.sync_api import Locator, Page


class PageAssertions:

    @staticmethod
    def assert_url_contains(
        page: Page,
        expected_text: str,
    ) -> None:

        current_url = page.url

        assert expected_text in current_url, (
            f"Expected '{expected_text}' to be present in URL "
            f"but found '{current_url}'"
        )

    @staticmethod
    def assert_title_contains(
        page: Page,
        expected_text: str,
    ) -> None:

        current_title = page.title()

        assert expected_text in current_title, (
            f"Expected '{expected_text}' to be present in title "
            f"but found '{current_title}'"
        )

    @staticmethod
    def assert_visible(
        locator: Locator,
    ) -> None:

        assert locator.is_visible(), (
            "Expected locator to be visible"
        )