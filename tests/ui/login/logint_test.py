import pytest
from src.sf_web.login.login_page import LoginPage

@pytest.fixture
def login_page():
    return LoginPage()

def test_login(login_page):
    login_page.open()
    login_page.login()
    assert login_page.is_logged_in()