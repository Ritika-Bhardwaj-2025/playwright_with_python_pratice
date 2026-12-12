from playwright.sync_api import Page, expect


def test_js_alert(page: Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    page.once("dialog", lambda dialog:dialog.accept())
    page.wait_for_timeout(3000)
    #above line will get the text from the alert message so if we want to accept it os not
    page.get_by_text("Click for JS Alert").click()
    page.wait_for_timeout(3000)
    expect(page.locator("#result")).to_have_text("You successfully clicked an alert")


def test_js_confirmation_cancel(page: Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    page.once("dialog", lambda dialog: dialog.dismiss())
    page.wait_for_timeout(3000)
    # above line will get the text from the alert message so if we want to accept it os not
    page.get_by_text("Click for JS Confirm").click()
    page.wait_for_timeout(3000)
    expect(page.locator("#result")).to_have_text("You clicked: Cancel")

def test_js_prompt_text(page: Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    page.once("dialog", lambda dialog: dialog.accept("playwright python course"))
    page.wait_for_timeout(3000)
    # above line will get the text from the alert message so if we want to accept it os not
    page.get_by_text("Click for JS Prompt").click()
    page.wait_for_timeout(3000)
    expect(page.locator("#result")).to_have_text("You entered: playwright python course")