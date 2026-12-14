
from playwright.sync_api import Page, expect


def login_as_standard_user(app_page: Page):
    app_page.locator('[data-test="username"]').fill("standard_user")
    app_page.locator('[data-test="password"]').fill("secret_sauce")
    app_page.locator('[data-test="login-button"]').click()

    expect(app_page.locator(".title")).to_have_text("Products")


def open_dynamic_catalog_page(app_page: Page, page_name: str):
    app_page.locator("#react-burger-menu-btn").click()

    dynamic_catalog = app_page.get_by_text(
        "Dynamic Catalog", exact=True
    )
    expect(dynamic_catalog).to_be_visible()
    dynamic_catalog.click()

    target_page = app_page.get_by_text(page_name, exact=True)
    expect(target_page).to_be_visible()
    target_page.click()


def get_product_images(app_page: Page):
    return app_page.locator(
        'img[alt^="Sauce Labs"], img[alt^="Test."]'
    )


# TC-027: Verify Spinner functionality

def test_TC027_spinner_loading_and_products_display(app_page: Page):
    login_as_standard_user(app_page)

    open_dynamic_catalog_page(app_page, "Spinner")

    expect(
        app_page.get_by_text("Dynamic Catalog - Spinner")
    ).to_be_visible()

    spinner_container = app_page.locator(
        '[data-test="dynamic-catalog-spinner-container"]'
    )

    expect(spinner_container).to_be_visible(timeout=10000)

    # Inspect spinner container HTML and CSS classes.
    print("\n--- SPINNER CONTAINER HTML ---")
    print(
        spinner_container.evaluate(
            "(element) => element.outerHTML"
        )
    )

    print("\n--- SPINNER CONTAINER CLASS ---")
    print(
        spinner_container.get_attribute("class")
    )

    # Verify loaded products.
    product_images = get_product_images(app_page)

    expect(product_images.first).to_be_visible(timeout=15000)

    print(
        "\nLoaded product image count:",
        product_images.count()
    )

    assert product_images.count() > 0, (
        "Products were not displayed after loading."
    )



# TC-028: Verify Reset App State functionality
def test_TC028_reset_app_state_clears_cart(app_page: Page):
    login_as_standard_user(app_page)

    # Add a product to the cart.
    backpack = app_page.locator(".inventory_item").filter(
        has_text="Sauce Labs Backpack"
    )

    backpack.get_by_role(
        "button", name="Add to cart"
    ).click()

    expect(
        app_page.locator(".shopping_cart_badge")
    ).to_have_text("1")

    # Open menu and reset application state.
    app_page.locator("#react-burger-menu-btn").click()

    reset_button = app_page.locator(
        '[data-test="reset-sidebar-link"]'
    )

    expect(reset_button).to_be_visible()
    reset_button.click()

    # Verify that the cart is empty.
    app_page.locator(".shopping_cart_link").click()

    expect(app_page).to_have_url(
        "https://www.saucedemo.com/cart.html"
    )

    expect(app_page.locator(".cart_item")).to_have_count(0)
    expect(
        app_page.locator(".shopping_cart_badge")
    ).to_have_count(0)
