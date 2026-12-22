import re
from playwright.sync_api import Page, expect

def test_login_save(page: Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_placeholder("Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123")
    page.get_by_role("button", name="Login").click()
    expect(page.locator("h6")).to_have_text("Dashboard")
    page.context.storage_state(path="state.json")
