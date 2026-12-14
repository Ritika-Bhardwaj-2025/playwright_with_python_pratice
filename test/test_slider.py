from playwright.sync_api import Page, expect

def test_slider(page: Page):
    page.set_viewport_size({"width": 1280, "height": 720})
    page.goto("https://practice-automation.com/slider/")
    slider = page.locator("#slideMe")
    expect(slider).to_have_value("25")
    page.wait_for_timeout(3000)
    slider.fill("75")
    expect(slider).to_have_value("75")
    page.wait_for_timeout(3000)
    slider_min = slider.get_attribute("min")
    slider_max = slider.get_attribute("max")
    slider.fill(slider_min)
    expect(slider).to_have_value(slider_min)
    page.wait_for_timeout(3000)
    slider.fill(slider_max)
    expect(slider).to_have_value(slider_max)
    page.wait_for_timeout(3000)

