import pytest
from playwright.sync_api import sync_playwright

BASE_URL = "https://www.saucedemo.com/"


@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(BASE_URL)

        yield page

        browser.close()

