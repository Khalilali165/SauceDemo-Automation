
from playwright.sync_api import Page, expect


def login_as_standard_user(app_page: Page):
    app_page.locator('[data-test="username"]').fill("standard_user")
    app_page.locator('[data-test="password"]').fill("secret_sauce")
    app_page.locator('[data-test="login-button"]').click()
    expect(app_page.locator(".title")).to_have_text("Products")


def test_TC011_sort_products_name_z_to_a(app_page: Page):
    login_as_standard_user(app_page)

    sort_dropdown = app_page.locator('[data-test="product-sort-container"]')
    sort_dropdown.select_option("za")

    product_names = app_page.locator(
        ".inventory_item_name"
    ).all_text_contents()

    expected_order = sorted(product_names, reverse=True)

    assert product_names == expected_order, (
        f"Products are not sorted Z-A.\n"
        f"Actual: {product_names}\n"
        f"Expected: {expected_order}"
    )


def test_TC012_sort_products_price_low_to_high(app_page: Page):
    login_as_standard_user(app_page)

    sort_dropdown = app_page.locator('[data-test="product-sort-container"]')
    sort_dropdown.select_option("lohi")

    price_elements = app_page.locator(
        ".inventory_item_price"
    ).all_text_contents()

    actual_prices = [
        float(price.replace("$", "")) for price in price_elements
    ]

    expected_prices = sorted(actual_prices)

    assert actual_prices == expected_prices, (
        f"Products are not sorted Low to High.\n"
        f"Actual: {actual_prices}\n"
        f"Expected: {expected_prices}"
    )


def test_TC013_sort_products_price_high_to_low(app_page: Page):
    login_as_standard_user(app_page)

    sort_dropdown = app_page.locator('[data-test="product-sort-container"]')
    sort_dropdown.select_option("hilo")

    price_elements = app_page.locator(
        ".inventory_item_price"
    ).all_text_contents()

    actual_prices = [
        float(price.replace("$", "")) for price in price_elements
    ]

    expected_prices = sorted(actual_prices, reverse=True)

    assert actual_prices == expected_prices, (
        f"Products are not sorted High to Low.\n"
        f"Actual: {actual_prices}\n"
        f"Expected: {expected_prices}"
    )
