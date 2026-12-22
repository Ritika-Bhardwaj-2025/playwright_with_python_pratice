from playwright.sync_api import Page
from pages.logging_page import LoginPage

def test_valid_login(page: Page):
    login = LoginPage(page) #creating an object of the class
    login.open()
    login.login("Admin", "admin123")