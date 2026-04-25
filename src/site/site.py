from third_party.webfmr.html_site import HtmlSite
from conftest import SETTINGS


class Site(HtmlSite):

    #@method __init__
    #@description It is the default constructor
    def __init__(self):
        super().__init__()
        self.set_browser( SETTINGS.get("browser"))
        self.set_URL( SETTINGS.get("url"))
    