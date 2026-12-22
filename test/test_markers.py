import pytest
from playwright.sync_api import Page, expect

URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"

@pytest.mark.smoke
def test_valid_login(page: Page):
    page.goto(URL)
    page.get_by_placeholder("Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123")
    page.get_by_role("button", name="Login").click()
    expect(page.locator("h6")).to_have_text("Dashboard")
    page.wait_for_timeout(5000)

@pytest.mark.regression
def test_invalid_login(page: Page):
    page.goto(URL)
    page.get_by_placeholder("Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123123")
    page.get_by_role("button", name="Login").click()
    expect(page.locator("//div[@class='orangehrm-login-error']/div/div//p")).to_have_text("Invalid credentials")
    page.wait_for_timeout(5000)