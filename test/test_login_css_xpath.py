import re
from playwright.sync_api import Page, expect

def test_has_title(page: Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    ############### css
    # page.locator("input[placeholder='Username']").fill("Admin")
    # page.locator("input[placeholder='Password']").fill("admin123")
    # page.locator("button[type='submit']").click()
    # page.locator(".oxd-userdropdown-img").click()
    # page.locator("body > div:nth-child(3) > div:nth-child(1) > div:nth-child(1) > header:nth-child(2) > div:nth-child(1) > div:nth-child(3) > ul:nth-child(1) > li:nth-child(1) > ul:nth-child(2) > li:nth-child(4) > a:nth-child(1)").click()
    # page.wait_for_timeout(5000)

    #################### xpath
    page.locator("//input[@placeholder='Username']").fill("Admin")
    page.locator("//input[@placeholder='Password']").fill("admin123")
    page.locator("//button[normalize-space()='Login']").click()
    page.locator("//img[@class='oxd-userdropdown-img']").click()
    page.locator("//a[normalize-space()='Logout']").click()
    page.wait_for_timeout(5000)
