from playwright.sync_api import Page,expect

def test_tooltip(page: Page):
    page.goto("https://jqueryui.com/tooltip/")
    page.wait_for_timeout(2000)
    frame = page.frame_locator(".demo-frame")
    textbox = frame.locator("#age")
    textbox.hover()
    tooltip = frame.locator(".ui-tooltip")
    print(tooltip.text_content())
    expect(tooltip).to_have_text("We ask for your age only for statistical purposes.")