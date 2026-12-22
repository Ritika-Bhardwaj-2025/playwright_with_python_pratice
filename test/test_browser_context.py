from playwright.sync_api import Page

def test_browser_context(page: Page):
    browser = page.context.browser
    context1 = browser.new_context()
    page1 = context1.new_page()
    page1.goto("https://www.saucedemo.com/")
    page1.wait_for_timeout(3000)
    page1.locator("#user-name").fill("standard_user")
    page1.locator("#password").fill("secret_sauce")
    page1.locator("#login-button").click()
    page1.wait_for_timeout(5000)

    context2 = browser.new_context()
    page2 = context2.new_page()
    page2.goto("https://www.saucedemo.com/")
    page2.wait_for_timeout(3000)
    page2.locator("#user-name").fill("locked_out_user")
    page2.locator("#password").fill("secret_sauce")
    page2.locator("#login-button").click()
    page2.wait_for_timeout(5000)

    context1.close()
    context2.close()