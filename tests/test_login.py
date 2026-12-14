
import pytest
from playwright.sync_api import Page, expect


@pytest.mark.smoke
def test_TC001_login_page_loads(app_page: Page, base_url: str):
    expect(app_page).to_have_url(base_url)
    expect(app_page.locator('[data-test="username"]')).to_be_visible()
    expect(app_page.locator('[data-test="password"]')).to_be_visible()
    expect(app_page.locator('[data-test="login-button"]')).to_be_visible()
    expect(app_page.locator('[data-test="login-button"]')).to_be_enabled()


def test_TC002_password_visibility(app_page: Page):
    password = app_page.locator('[data-test="password"]')
    password.fill("secret_sauce")

    # Verify a Show/Hide password control exists.
    visibility_control = app_page.get_by_role(
        "button", name="Show password"
    )
    expect(visibility_control).to_be_visible()


def test_TC003_login_with_empty_password(app_page: Page):
    app_page.locator('[data-test="username"]').fill("standard_user")
    app_page.locator('[data-test="login-button"]').click()

    expect(app_page.locator('[data-test="error"]')).to_contain_text(
        "Password is required"
    )


def test_TC004_login_with_valid_credentials(app_page: Page):
    app_page.locator('[data-test="username"]').fill("standard_user")
    app_page.locator('[data-test="password"]').fill("secret_sauce")
    app_page.locator('[data-test="login-button"]').click()

    expect(app_page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(app_page.locator(".title")).to_have_text("Products")


def test_TC005_login_with_locked_out_user(app_page: Page):
    app_page.locator('[data-test="username"]').fill("locked_out_user")
    app_page.locator('[data-test="password"]').fill("secret_sauce")
    app_page.locator('[data-test="login-button"]').click()

    expect(app_page.locator('[data-test="error"]')).to_contain_text(
        "Sorry, this user has been locked out"
    )


def test_TC006_login_with_performance_glitch_user(app_page: Page):
    app_page.locator('[data-test="username"]').fill("performance_glitch_user")
    app_page.locator('[data-test="password"]').fill("secret_sauce")
    app_page.locator('[data-test="login-button"]').click()

    # Wait for the actual Products page to load.
    expect(
        app_page.locator(".inventory_container")
    ).to_be_visible(timeout=30000)

    # Verify Products heading.
    expect(
        app_page.locator(".title")
    ).to_have_text("Products", timeout=10000)

    # Verify all six products are displayed.
    expect(
        app_page.locator(".inventory_item")
    ).to_have_count(6, timeout=10000)



def test_TC007_login_with_invalid_username(app_page: Page):
    app_page.locator('[data-test="username"]').fill("invalid_username")
    app_page.locator('[data-test="password"]').fill("secret_sauce")
    app_page.locator('[data-test="login-button"]').click()

    expect(app_page.locator('[data-test="error"]')).to_contain_text(
        "Username and password do not match"
    )
