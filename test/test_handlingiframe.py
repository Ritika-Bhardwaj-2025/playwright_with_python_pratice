from playwright.sync_api import Page, expect


def test_iframe(page: Page):
    page.goto("https://practice-automation.com/iframes/")
    top_frame = page.frame_locator("#iframe-1")
    page.wait_for_timeout(3000)
    expect(top_frame.locator("body")).to_contain_text("Playwright")
    page.wait_for_timeout(3000)
    bottom_frame = page.frame_locator("#iframe-2")
    expect(bottom_frame.locator("body")).to_contain_text("Selenium")