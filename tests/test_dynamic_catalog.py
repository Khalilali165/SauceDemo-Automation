
from playwright.sync_api import Page, expect


def login_as_standard_user(app_page: Page):
    app_page.locator('[data-test="username"]').fill("standard_user")
    app_page.locator('[data-test="password"]').fill("secret_sauce")
    app_page.locator('[data-test="login-button"]').click()

    expect(app_page.locator(".title")).to_have_text("Products")


def open_lazy_load_page(app_page: Page):
    app_page.locator("#react-burger-menu-btn").click()

    dynamic_catalog = app_page.get_by_text(
        "Dynamic Catalog", exact=True
    )
    expect(dynamic_catalog).to_be_visible()
    dynamic_catalog.click()

    lazy_load = app_page.get_by_text("Lazy Load", exact=True)
    expect(lazy_load).to_be_visible()
    lazy_load.click()

    expect(
        app_page.get_by_text("Dynamic Catalog - Lazy Load")
    ).to_be_visible()


def get_product_images(app_page: Page):
    return app_page.locator(
        'img[alt^="Sauce Labs"], img[alt^="Test."]'
    )


def scroll_and_wait(app_page: Page):
    app_page.evaluate(
        "window.scrollTo(0, document.body.scrollHeight)"
    )
    app_page.wait_for_timeout(2500)


def test_TC025_dynamic_catalog_lazy_load_initial_display(app_page: Page):
    login_as_standard_user(app_page)
    open_lazy_load_page(app_page)

    product_images = get_product_images(app_page)

    expect(product_images.first).to_be_visible()

    initial_count = product_images.count()
    assert initial_count > 0, "No initial product images displayed."

    scroll_and_wait(app_page)

    final_count = product_images.count()

    assert final_count >= initial_count, (
        f"Product images disappeared after scrolling. "
        f"Initial: {initial_count}, Final: {final_count}"
    )


def test_TC026_dynamic_catalog_continuous_lazy_load(app_page: Page):
    login_as_standard_user(app_page)
    open_lazy_load_page(app_page)

    product_images = get_product_images(app_page)

    initial_count = product_images.count()
    assert initial_count > 0, "No initial product images displayed."

    for _ in range(5):
        scroll_and_wait(app_page)

    final_count = product_images.count()

    assert final_count > initial_count, (
        f"No additional products were detected after scrolling. "
        f"Initial: {initial_count}, Final: {final_count}"
    )
