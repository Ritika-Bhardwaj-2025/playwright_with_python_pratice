from playwright.sync_api import Page, expect


def test_dropdown(page: Page):
    page.goto("https://practice-automation.com/form-fields/")
    dropdown = page.locator("#automation")
    dropdown.scroll_into_view_if_needed()
    expect(dropdown).to_be_visible()
    dropdown.click()
    page.wait_for_timeout(3000)
    options = dropdown.locator("option")
    expect(options).to_have_count(4)
    expected_data = [
        ("default",""),
        ("yes","Yes"),
        ("no","No"),
        ("undecided","Undecided")
    ]
    for i in range (len(expected_data)):
        expect(options.nth(i)).to_have_attribute("value",expected_data[i][0])

    page.wait_for_timeout(3000)
    dropdown.select_option(value="yes")
    expect(dropdown).to_have_value("yes")
    page.wait_for_timeout(3000)
