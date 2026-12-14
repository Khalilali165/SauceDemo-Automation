
from playwright.sync_api import Page, expect


def test_TC009_login_with_visual_user(app_page: Page):
    # Step 1: Enter Visual User credentials
    app_page.locator('[data-test="username"]').fill("visual_user")
    app_page.locator('[data-test="password"]').fill("secret_sauce")

    # Step 2: Click Login
    app_page.locator('[data-test="login-button"]').click()

    # Step 3: Verify Products page is loaded
    expect(app_page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    # Step 4: Verify inventory page and Products heading
    expect(app_page.locator(".inventory_container")).to_be_visible()
    expect(app_page.locator(".title")).to_have_text("Products")

    # Step 5: Verify product cards are displayed
    expect(app_page.locator(".inventory_item")).to_have_count(6)
