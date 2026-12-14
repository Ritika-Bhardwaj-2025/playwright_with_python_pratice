from playwright.sync_api import Page, expect

def test_screencast(page: Page):
    page.set_viewport_size({"width": 1280, "height": 720})
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.wait_for_timeout(2000)
    page.screencast.start(path="screencast.mp4", fps=50)
    page.screencast.show_actions(position= "top-right", duration=2000, font_size= 22)
    page.screencast.show_chapter(title="Orange HRM screencast Demo", description="This is a demo chapter",
                                 duration=5000)
    username = page.locator("input[name='username']")
    password = page.locator("input[name='password']")
    username.fill("Admin")
    password.fill("admin123")
    page.locator("button[type='submit']").click()
    page.wait_for_timeout(2000)

    page.screencast.stop()
