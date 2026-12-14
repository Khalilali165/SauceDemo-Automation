
from playwright.sync_api import Page, expect


def login_and_add_products(app_page: Page):
    """Login and add two products before checkout."""
    app_page.locator('[data-test="username"]').fill("standard_user")
    app_page.locator('[data-test="password"]').fill("secret_sauce")
    app_page.locator('[data-test="login-button"]').click()

    expect(app_page.locator(".title")).to_have_text("Products")

    app_page.locator(".inventory_item").filter(
        has_text="Sauce Labs Onesie"
    ).get_by_role("button", name="Add to cart").click()

    app_page.locator(".inventory_item").filter(
        has_text="Sauce Labs Fleece Jacket"
    ).get_by_role("button", name="Add to cart").click()

    app_page.locator(".shopping_cart_link").click()
    expect(app_page.locator(".cart_item")).to_have_count(2)


def open_checkout_information(app_page: Page):
    login_and_add_products(app_page)
    app_page.get_by_role("button", name="Checkout").click()


def enter_checkout_information(app_page: Page):
    app_page.locator('[data-test="firstName"]').fill("Khalil")
    app_page.locator('[data-test="lastName"]').fill("Ali")
    app_page.locator('[data-test="postalCode"]').fill("79250")


def test_TC019_checkout_information_page_loads(app_page: Page):
    open_checkout_information(app_page)

    expect(app_page).to_have_url(
        "https://www.saucedemo.com/checkout-step-one.html"
    )

    expect(app_page.locator('[data-test="firstName"]')).to_be_visible()
    expect(app_page.locator('[data-test="lastName"]')).to_be_visible()
    expect(app_page.locator('[data-test="postalCode"]')).to_be_visible()
    expect(app_page.locator('[data-test="continue"]')).to_be_visible()


def test_TC020_checkout_overview_displays_order_details(app_page: Page):
    open_checkout_information(app_page)
    enter_checkout_information(app_page)

    app_page.locator('[data-test="continue"]').click()

    expect(app_page).to_have_url(
        "https://www.saucedemo.com/checkout-step-two.html"
    )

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

    expect(app_page.locator(".summary_info")).to_be_visible()
    expect(app_page.locator(".summary_subtotal_label")).to_be_visible()
    expect(app_page.locator(".summary_tax_label")).to_be_visible()
    expect(app_page.locator(".summary_total_label")).to_be_visible()

    expect(app_page.get_by_text("Payment Information")).to_be_visible()
    expect(app_page.get_by_text("Shipping Information")).to_be_visible()


def test_TC021_finish_order_successfully(app_page: Page):
    open_checkout_information(app_page)
    enter_checkout_information(app_page)

    app_page.locator('[data-test="continue"]').click()

    expect(app_page.locator(".cart_item")).to_have_count(2)

    app_page.locator('[data-test="finish"]').click()

    expect(app_page).to_have_url(
        "https://www.saucedemo.com/checkout-complete.html"
    )

    expect(app_page.locator(".complete-header")).to_be_visible()
    expect(app_page.locator(".complete-header")).to_contain_text(
        "Thank you for your order"
    )

    expect(app_page.get_by_role("button", name="Back Home")).to_be_visible()
    expect(
        app_page.get_by_role("button", name="Generate PDF Order")
    ).to_be_visible()


def test_TC022_generate_pdf_order(app_page: Page):
    open_checkout_information(app_page)
    enter_checkout_information(app_page)

    app_page.locator('[data-test="continue"]').click()
    app_page.locator('[data-test="finish"]').click()

    expect(app_page.locator(".complete-header")).to_be_visible()

    with app_page.expect_download() as download_info:
        app_page.get_by_role(
            "button", name="Generate PDF Order"
        ).click()

    download = download_info.value

    assert download.suggested_filename.lower().endswith(".pdf"), (
        f"Expected a PDF file, got: {download.suggested_filename}"
    )

    download_path = download.path()
    assert download_path is not None
    assert download_path.stat().st_size > 0
