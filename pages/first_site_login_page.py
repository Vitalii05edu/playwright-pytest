from pathlib import Path
from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.authorization_button = page.locator('a[href="/ui/login.html"]')
        self.key_button = page.locator('#ecp')
        self.key_input = page.locator('input[type=file]')
        self.password_input = page.locator('input[type=password]')
        self.check_button = page.get_by_role('button', name='Перевірити')
        self.error_text = page.get_by_text('Помилка')

    def click_authorization(self):
        self.authorization_button.click()

    def click_key(self):
        self.key_button.click()

    def enter_key(self, key_path: Path):
        self.key_input.set_input_files(str(key_path))

    def enter_password(self, password_path: Path):
        with open(password_path, encoding='utf-8') as p:
            password = p.read()
        self.password_input.fill(password)

    def click_check(self):
        self.check_button.click()

    def show_error(self):
        expect(self.error_text).to_be_hidden()
    