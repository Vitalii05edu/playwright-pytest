from playwright.sync_api import Page, expect

class ProfilePage:
    def __init__(self, page: Page):
        self.page = page
        self.end_link = page.get_by_role('link', name='Завершити сеанс')

    def is_link_visible(self):
        expect(self.end_link).to_be_visible()