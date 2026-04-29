from selenium.webdriver.common.by import By
from third_party.webfmr.html_page import HtmlPage
from third_party.webfmr.helements.hinput import HInput
from third_party.webfmr.helements.hpassword import HPassword
from third_party.webfmr.helements.hsubmit import HSubmit

class LoginPage(HtmlPage):
    # @method __init__
    # @description Default constructor.
    def __init__(self):
        super().__init__()
        self._Username = "edison"
        self._Password = "123acceliot!"
        
        # Componentes actualizados segun inspeccion real
        self.mUserName_input = HInput(By.ID, "loginForm_username")
        self.mPassword_input = HPassword(By.ID, "loginForm_password")
        self.mSubmit_button = HSubmit(By.CSS_SELECTOR, ".edge-login-form-button")

    # @method _init_ements
    # @description Initialize the web elements.
    def _init_elements(self):
        pass

    def login(self, user=None, password=None):
        """Realiza el login en la plataforma."""
        u = user or self._Username
        p = password or self._Password
        
        self.mUserName_input.set_value(u)
        self.mPassword_input.set_value(p)
        self.mSubmit_button.click()