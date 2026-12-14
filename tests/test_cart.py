
from playwright.sync_api import Page, expect


def login_as_standard_user(app_page: Page):
    app_page.locator('[data-test="username"]').fill("standard_user")
    app_page.locator('[data-test="password"]').fill("secret_sauce")
    app_page.locator('[data-test="login-button"]').click()

    expect(app_page.locator(".title")).to_have_text("Products")


def add_product(app_page: Page, product_name: str):
    product = app_page.locator(".inventory_item").filter(
        has_text=product_name
    )
    product.get_by_role("button", name="Add to cart").click()


def add_two_products(app_page: Page):
    add_product(app_page, "Sauce Labs Onesie")
    add_product(app_page, "Sauce Labs Fleece Jacket")


def open_cart(app_page: Page):
    app_page.locator(".shopping_cart_link").click()
    expect(app_page).to_have_url(
        "https://www.saucedemo.com/cart.html"
    )


def test_TC014_add_multiple_products_to_cart(app_page: Page):
    login_as_standard_user(app_page)

    add_product(app_page, "Sauce Labs Bolt T-Shirt")
    add_product(app_page, "Sauce Labs Onesie")
    add_product(app_page, "Sauce Labs Fleece Jacket")

    # Verify cart count
    expect(app_page.locator(".shopping_cart_badge")).to_have_text("3")


def test_TC015_verify_cart_displays_selected_products(app_page: Page):
    login_as_standard_user(app_page)

    add_product(app_page, "Sauce Labs Bolt T-Shirt")
    add_product(app_page, "Sauce Labs Onesie")
    add_product(app_page, "Sauce Labs Fleece Jacket")

    open_cart(app_page)

    cart_items = app_page.locator(".cart_item")
    expect(cart_items).to_have_count(3)

    expected_products = {
        "Sauce Labs Bolt T-Shirt": "$15.99",
        "Sauce Labs Onesie": "$7.99",
        "Sauce Labs Fleece Jacket": "$49.99",
    }

    for product_name, expected_price in expected_products.items():
        item = cart_items.filter(has_text=product_name)

        expect(item).to_have_count(1)
        expect(item.locator(".inventory_item_name")).to_have_text(
            product_name
        )
        expect(item.locator(".inventory_item_price")).to_have_text(
            expected_price
        )
        expect(item.locator(".cart_quantity")).to_have_text("1")
        expect(item.get_by_role("button", name="Remove")).to_be_visible()

    expect(
        app_page.get_by_role("button", name="Continue Shopping")
    ).to_be_visible()

    expect(
        app_page.get_by_role("button", name="Checkout")
    ).to_be_visible()


def test_TC016_remove_product_from_cart(app_page: Page):
    login_as_standard_user(app_page)

    add_product(app_page, "Sauce Labs Bolt T-Shirt")
    add_product(app_page, "Sauce Labs Onesie")
    add_product(app_page, "Sauce Labs Fleece Jacket")

    open_cart(app_page)

    bolt_item = app_page.locator(".cart_item").filter(
        has_text="Sauce Labs Bolt T-Shirt"
    )

    bolt_item.get_by_role("button", name="Remove").click()

    # Verify selected product is removed
    expect(
        app_page.locator(".cart_item").filter(
            has_text="Sauce Labs Bolt T-Shirt"
        )
    ).to_have_count(0)

    # Verify two products remain
    expect(app_page.locator(".cart_item")).to_have_count(2)
    expect(app_page.locator(".shopping_cart_badge")).to_have_text("2")


def test_TC017_continue_shopping_redirects_to_products(app_page: Page):
    login_as_standard_user(app_page)

    add_two_products(app_page)
    open_cart(app_page)

    app_page.get_by_role(
        "button", name="Continue Shopping"
    ).click()

    # Verify Products page opens
    expect(app_page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )
    expect(app_page.locator(".title")).to_have_text("Products")


def test_TC018_continue_shopping_retains_cart_items(app_page: Page):
    login_as_standard_user(app_page)

    add_two_products(app_page)
    open_cart(app_page)

    app_page.get_by_role(
        "button", name="Continue Shopping"
    ).click()

    # Verify redirection
    expect(app_page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    # Verify cart items are retained
    expect(app_page.locator(".shopping_cart_badge")).to_have_text("2")

    open_cart(app_page)

    expect(app_page.locator(".cart_item")).to_have_count(2)

    expect(
        app_page.locator(".cart_item").filter(
            has_text="Sauce Labs Onesie"
        )
    ).to_have_count(1)

    expect(
        app_page.locator(".cart_item").filter(
            has_text="Sauce Labs Fleece Jacket"
        )
    ).to_have_count(1)
