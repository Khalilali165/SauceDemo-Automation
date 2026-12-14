import logging
import os
from pathlib import Path

import pytest
from dotenv import load_dotenv

load_dotenv()
BASE_URL = os.getenv("BASE_URL", "").strip()


def pytest_configure():
    Path("reports").mkdir(exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler("reports/test-execution.log", encoding="utf-8"),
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

# browser ko achy say dhekna kya ho raha hai
# @pytest.fixture(scope="session")
# def browser_type_launch_args(browser_type_launch_args):
#     return {
#         **browser_type_launch_args,
#         "slow_mo": 1000,
#     }