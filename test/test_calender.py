from playwright.sync_api import Page, expect

def test_calender(page: Page):
    expected_year = "2028"
    expected_day = "20"
    expected_hour = "10"
    expected_minute = "10"
    expected_am_pm = "PM"

    page.goto("https://automationtesting.co.uk/datepicker.html")
    page.wait_for_timeout(2000)
    date_picker = page.locator("#basicDate")
    date_picker.click()
    page.wait_for_timeout(2000)
    next_month = page.locator(".flatpickr-next-month").first
    next_month.click()
    page.wait_for_timeout(2000)

    year_input = page.locator(".numInput.cur-year").first
    year_input.click()
    year_input.type(expected_year)
    page.wait_for_timeout(2000)

    day_input = page.locator(f"//span[@class='flatpickr-day ' and text()='{expected_day}']").first
    day_input.click()
    page.wait_for_timeout(2000)

    hour_input = page.locator(".numInput.flatpickr-hour").first
    hour_input.click()
    hour_input.press("Control+A")
    hour_input.type(expected_hour)
    page.wait_for_timeout(2000)

    minute_input = page.locator(".numInput.flatpickr-minute").first
    minute_input.click()
    minute_input.press("Control+A")
    minute_input.type(expected_minute)
    page.wait_for_timeout(2000)

    am_pm_input = page.locator(".flatpickr-am-pm").first
    current_am_pm_value = am_pm_input.text_content().strip()
    if current_am_pm_value != expected_am_pm:
        am_pm_input.click()
    page.wait_for_timeout(2000)

    selected_value = date_picker.input_value()
    print(f"Selected value: {selected_value}")
    assert expected_year in selected_value
    assert expected_day in selected_value
    assert "22:10" in selected_value
    expect(date_picker).not_to_be_empty()