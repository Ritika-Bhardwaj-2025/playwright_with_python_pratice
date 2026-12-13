from playwright.sync_api import Page, expect

def test_calender(page: Page):
    expected_year = "2028"
    expected_month = "January"
    expected_
    page.goto("https://automationtesting.co.uk/datepicker.html")
    page.wait_for_timeout(2000)
