import re
from playwright.sync_api import Page, expect

def test_has_title(page: Page):
    page.goto("https://playwright.dev/")

    # Expect a title "to contain" a substring.
    expect(page).to_have_title(re.compile("Playwright"))

def test_get_started_link(page: Page):
    page.goto("https://playwright.dev/")

    # Click the get started link.
    page.get_by_role("link", name="Get started").click()

    # Expects page to have a heading with the name of Installation.
    expect(page.get_by_role("heading", name="Installation")).to_be_visible()


########################## NOTE ############################
# --browser --> to use for different browser (eg : webkit, firefox, chrome, safari)
# --headed ----> to see the UI part
# pytest filename.py
# pytest -k testcase_name
# pytest --numprocesses 2    ----> parallel execution (first execute this command "pip install pytest-xdist")
# and in place of 2 we can also use 'auto' this will use the number of cpu in the machine.