from playwright.sync_api import Page


class BasePage:
    """Shared browser-page helpers. Put app-specific behavior in dedicated page classes."""

    def __init__(self, page: Page):
        self.page = page

    def open(self, url: str) -> None:
        self.page.goto(url)

    def title(self) -> str:
        return self.page.title()
