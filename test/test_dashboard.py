from playwright.sync_api import expect

def test_dashboard(logged_in_page):
    expect(logged_in_page.locator("h6")).to_have_text("Dashboard")
    logged_in_page.wait_for_timeout(5000)
