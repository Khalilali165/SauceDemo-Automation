
from playwright.sync_api import Page, expect


def login_as_standard_user(app_page: Page):
    app_page.locator('[data-test="username"]').fill("standard_user")
    app_page.locator('[data-test="password"]').fill("secret_sauce")
    app_page.locator('[data-test="login-button"]').click()

    expect(app_page.locator(".title")).to_have_text("Products")


def open_navigation_menu(app_page: Page):
    app_page.locator("#react-burger-menu-btn").click()

    expect(
        app_page.locator(".bm-menu")
    ).to_be_visible()


def test_TC023_navigation_menu_opens_successfully(app_page: Page):
    login_as_standard_user(app_page)
    open_navigation_menu(app_page)

    menu = app_page.locator(".bm-menu")

    expect(menu.get_by_text("All Items")).to_be_visible()
    expect(menu.get_by_text("Dynamic Catalog")).to_be_visible()
    expect(menu.get_by_text("About")).to_be_visible()
    expect(menu.get_by_text("Logout")).to_be_visible()
    expect(menu.get_by_text("Reset App State")).to_be_visible()


def test_TC024_all_items_navigation(app_page: Page):
    login_as_standard_user(app_page)
    open_navigation_menu(app_page)

    app_page.locator("#inventory_sidebar_link").click()

    expect(app_page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    expect(app_page.locator(".title")).to_have_text("Products")
    expect(app_page.locator(".inventory_container")).to_be_visible()
    expect(app_page.locator(".inventory_item")).to_have_count(6)
