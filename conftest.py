import pytest
from playwright.sync_api import sync_playwright
from utils.credentials import get_pairs
from dotenv import load_dotenv

load_dotenv()

def pytest_generate_tests(metafunc):
    if {'key_path', 'password_path'}.issubset(metafunc.fixturenames):
        pairs = get_pairs()
        metafunc.parametrize('key_path, password_path', pairs)

@pytest.fixture(scope='session')
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    page = browser.new_page()
    yield page
    page.close()