
import pytest
from playwright.sync_api import Page, expect


@pytest.mark.smoke
def test_homepage_opens(app_page: Page, base_url: str):
    # Verify SauceDemo login page URL
    expect(app_page).to_have_url(base_url)

    # Verify login page elements
    expect(app_page.locator('[data-test="username"]')).to_be_visible()
    expect(app_page.locator('[data-test="password"]')).to_be_visible()
    expect(app_page.locator('[data-test="login-button"]')).to_be_visible()

    # Verify login button is enabled
    expect(app_page.locator('[data-test="login-button"]')).to_be_enabled()
