from pathlib import Path
from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.enter_button = page.get_by_role('button', name='Електронний підпис')
        self.key_input = page.locator('#files')
        self.password_input = page.locator('input[type=password]')
        self.read_button = page.get_by_role('button', name='Зчитати')
        self.next_button = page.get_by_role('button', name='Далі')
        self.error_text = page.get_by_text('Виникла помилка')

    def click_enter(self):
        self.enter_button.click()

    def enter_key(self, key_path: Path):
        self.key_input.set_input_files(str(key_path))

    def enter_password(self, password_path: Path):
        with open(password_path, encoding='utf-8') as p:
            password = p.read()
        self.password_input.fill(password)

    def click_read(self):
        self.read_button.click()

    def click_next(self):
        self.next_button.click()

    def show_error(self):
        expect(self.error_text).to_be_hidden()