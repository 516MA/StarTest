from third_party.webfmr.html_site import HtmlSite
from src.sf_web.login.login_page import LoginPage

# @
class StarFlex( HtmlSite ):
    # @method __init__
    # @description Default constructor.
    def __init__(self, url = "http://localhost/starflex"):
        super().__init__()
        self.set_URL( url )

    # @method create_home_page
    # @description It method created a Htmlpage to the Home page, this method is used to be
    #               override by the child class,
    def get_home_page(self):
        return LoginPage( self._driver )
    # @method _get_chrome_options