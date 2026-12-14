
import logging
import os
import re
from pathlib import Path

import pytest
import pytest_html
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "").strip()

REPORTS_DIR = Path("reports")
SCREENSHOTS_DIR = Path("screenshots")


def pytest_configure():
    REPORTS_DIR.mkdir(exist_ok=True)
    SCREENSHOTS_DIR.mkdir(exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(
                REPORTS_DIR / "test-execution.log",
                encoding="utf-8",
            ),
        ],
        force=True,
    )


@pytest.fixture(scope="session")
def base_url() -> str:
    if not BASE_URL:
        pytest.fail(
            "BASE_URL is missing. Copy .env.example to .env and configure it.",
            pytrace=False,
        )

    return BASE_URL.rstrip("/") + "/"


@pytest.fixture
def app_page(page, base_url):
    """Open a fresh page at the configured application URL."""
    page.goto(base_url)
    return page



@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Capture and attach screenshot when a test call fails."""

    outcome = yield
    report = outcome.get_result()

    # Capture only actual test execution failures.
    if not report.failed or report.when != "call":
        return

    page = item.funcargs.get("page")

    if page is None:
        page = item.funcargs.get("app_page")

    if page is None:
        logging.warning("No Playwright page available for %s", item.nodeid)
        return

    try:
        if page.is_closed():
            logging.warning("Page already closed for %s", item.nodeid)
            return

        test_name = re.sub(r"[^a-zA-Z0-9_-]", "_", item.name)
        screenshot_path = (
            SCREENSHOTS_DIR / f"{test_name}_failure.png"
        )

        page.screenshot(
            path=str(screenshot_path),
            full_page=True,
            mask=[page.locator('input[type="password"]')],
        )

        # Attach screenshot to pytest-html report.
        extras = getattr(report, "extras", [])
        extras.append(
            pytest_html.extras.image(
                str(screenshot_path),
                mime_type="image/png",
                name="Failure Screenshot",
            )
        )
        report.extras = extras

        logging.error("Failure screenshot saved: %s", screenshot_path)

    except Exception:
        logging.exception(
            "Could not capture or attach screenshot for %s",
            item.nodeid,
        )




# browser ko achy say dhekna kya ho raha hai
# @pytest.fixture(scope="session")
# def browser_type_launch_args(browser_type_launch_args):
#     return {
#         **browser_type_launch_args,
#         "slow_mo": 1000,
#     }