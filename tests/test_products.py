
from playwright.sync_api import Page, expect


def test_TC010_products_displayed_correctly(app_page: Page):
    # Step 1: Login with standard_user
    app_page.locator('[data-test="username"]').fill("standard_user")
    app_page.locator('[data-test="password"]').fill("secret_sauce")
    app_page.locator('[data-test="login-button"]').click()

    # Step 2: Verify Products page
    expect(app_page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )
    expect(app_page.locator(".title")).to_have_text("Products")

    # Step 3: Verify all six product cards
    products = app_page.locator(".inventory_item")
    expect(products).to_have_count(6)

    # Step 4: Verify each product's details
    for index in range(6):
        product = products.nth(index)

        expect(product.locator(".inventory_item_name")).to_be_visible()
        expect(product.locator(".inventory_item_desc")).to_be_visible()
        expect(product.locator(".inventory_item_price")).to_be_visible()
        expect(product.locator(".inventory_item_img img")).to_be_visible()
        expect(
            product.get_by_role("button", name="Add to cart")
        ).to_be_visible()
