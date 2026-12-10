import os
from pathlib import Path
from playwright.sync_api import Page
from pages.second_site_login_page import LoginPage
from pages.second_site_profile_page import ProfilePage

url = os.getenv('BASE_URL')

def test_digital_signature(page: Page, key_path: Path, password_path: Path):
    login_page = LoginPage(page)
    profile_page = ProfilePage(page)

    page.goto(url)
    login_page.click_enter()
    login_page.enter_key(key_path)
    login_page.enter_password(password_path)
    login_page.click_read()

    login_page.show_error()

    login_page.click_next()
    
    profile_page.is_link_visible()