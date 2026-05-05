import os
from selenium.webdriver.common.by import By
from third_party.webfmr.html_page import HtmlPage
from third_party.webfmr.helements import HInput, HPassword, HSubmit

class LoginPage(HtmlPage):
    # @method __init__
    # @description Default constructor.
    def __init__(self, driver = None, url=""):
        super().__init__(driver, url)
        self._Username = "edison"
        self._Password = "123acceliot!"
        current_dir = os.path.dirname(os.path.abspath(__file__))
   
        # Componentes actualizados segun inspeccion real
        json_path = os.path.join(current_dir, "username_filters.json")
        self.mUserName_input = HInput(self._driver, json_path)

        json_path = os.path.join(current_dir, "pwd_filters.json")
        self.mPassword_input = HPassword(self._driver, json_path)

        json_path = os.path.join(current_dir, "login_filters.json")
        self.mLogin_button = HSubmit( self._driver, json_path )

    # @method is_this_page
    # @description It check if the current page is the login page.
    # @return bool It is True if the current page is the login page, False otherwise.
    def is_this_page(self):
        return self.mUserName_input.exists()

    # @method login
    # @description It login in the platform.
    # @param user str The user name.
    # @param password str The password.
    def login(self, user=None, password=None):
        u = user or self._Username
        p = password or self._Password
        self.mUserName_input.set_value(u)
        self.mPassword_input.set_value(p)
        self.mLogin_button.click()