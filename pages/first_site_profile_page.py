from playwright.sync_api import Page, expect

class ProfilePage:
    def __init__(self, page: Page):
        self.page = page
        self.cabinet_button = page.get_by_role('button', name='Редагувати профіль')

    def is_button_visible(self):
        expect(self.cabinet_button).to_be_visible()