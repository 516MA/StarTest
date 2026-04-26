from selenium.webdriver.common.by import By
from third_party.webfmr.html_page import HtmlPage
from third_party.webfmr.html_element import HtmlElement
class LoginPage(HtmlPage):
    # @method __init__
    # @description Default constructor.
    def __init__(self):
        super().__init__()
        self._Username = "admin"
        self._Password = "[PASSWORD]"
        self.mUserName_input = HtmlElement( By.ID, "txtUserName" )
        self.mPassword_input = HtmlElement( By.ID, "txtPassword" )
        self.mSubmit_button = HtmlElement( By.ID, "btnSubmit" )

    def _init_elements( self ):
        pass