import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://playwright.dev/")
    page.get_by_role("link", name="Get started").click()
    page.get_by_role("link", name="Setting up CI").click()
    page.get_by_role("link", name="How to set up GitHub Actions").click()
    page.get_by_text(".github/workflows", exact=True).click()
    page.get_by_role("heading", name="Setting up GitHub").click()
    page.get_by_role("link", name="API", exact=True).click()
    expect(page.get_by_role("heading", name="Playwright Library")).to_be_visible()
