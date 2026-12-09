import re
from playwright.sync_api import Page, expect

def test_has_title(page: Page):
    page.goto("https://www.saucedemo.com/")

    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()
    page.wait_for_timeout(5000)

    # product1 = page.locator('.inventory_item').filter(has_text='Sauce Labs Bike Light')
    # product1.locator('button:has-text("Add to cart")').click()
    # page.wait_for_timeout(5000)

    #another way of doing things
    product1 = page.locator('.inventory_item').filter(has=page.locator('button.btn_inventory'))
    product1.first.locator("button").click()
    page.wait_for_timeout(5000)