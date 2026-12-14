
from playwright.sync_api import Page, expect


def test_TC008_logout(app_page: Page):
    # Step 1: Login with standard user
    app_page.locator('[data-test="username"]').fill("standard_user")
    app_page.locator('[data-test="password"]').fill("secret_sauce")
    app_page.locator('[data-test="login-button"]').click()

    # Step 2: Verify successful login
    expect(app_page.locator(".inventory_container")).to_be_visible()

    # Step 3: Open navigation menu
    app_page.locator("#react-burger-menu-btn").click()

    # Step 4: Verify Logout option
    logout_link = app_page.locator('[data-test="logout-sidebar-link"]')
    expect(logout_link).to_be_visible()

    # Step 5: Click Logout
    logout_link.click()

    # Step 6: Verify user is redirected to Login page
    expect(app_page).to_have_url("https://www.saucedemo.com/")
    expect(app_page.locator('[data-test="username"]')).to_be_visible()
    expect(app_page.locator('[data-test="password"]')).to_be_visible()
    expect(app_page.locator('[data-test="login-button"]')).to_be_visible()
