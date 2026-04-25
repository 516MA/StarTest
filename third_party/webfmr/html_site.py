from selenium import webdriver
from .html_page import HtmlPage

# @class 
# @decription 
# @param
# @return 
class HtmlSite:
    BROWSER_FIREFOX = "firefox" # It is the specification to use 
    BROWSER_CHROME = "chrome"
    BROWSER_EDGE = "edge"
    # @method __init__
    # @description Default constructor.
    def __init__(self):
        self._URL = "http://www.google.com"
        self._is_open = False
        self._browser = HtmlSite.BROWSER_CHROME
        self._driver = None

    # @mehod is_open
    # @description It return teh state of the site.
    # @return bool It is ture the site has been open
    def is_open(self):
        return self._is_open
    
    #@method set_URL
    #@description It specify the URL of the site
    #@param url stg It is the url of the host of web site where the interactions will be executed.
    def set_URL( self, url ):
        self._URL = url

    #@method get_url
    #@description It is the url where the application do the interaction.
    #@return str It is the current url used by the framework.
    def get_URL( self ):
        return self._URL

    # @method def set_browser
    # @decription It specify the browser to be used.
    # @param browser str It is the browser to be used.
    def set_browser( self, browser ):
        if( browser is None):
            return

        browser = browser.lower()
        if( browser == "" ):
            return 
        
        self._browser = browser.lower()
    # @method create_home_page
    # @description It method created a Htmlpage to the Home page, this method is used to be
    #               override by the child class,
    def get_home_page(self, driver):
        return HtmlPage( self._driver )
    # @method _launch
    # @decription It launch the specified browser using the spcified URL and return 
    #               the HtmlPage of the Home page of the browser, if a problem
    #               is detected then a None value is returned.
    # @param browser_name str It is the name of the browser.
    #### @param home_url str It is the name of the browser.
    # @return It is the HTML page related to the home page of the url.
    def _launch(self,browser_name ):
        if browser_name.lower() == "chrome":
            self._driver = webdriver.Chrome()
        elif browser_name.lower() == "firefox":
            self._driver = webdriver.Firefox()
        elif browser_name.lower() == "edge":
            self._driver = webdriver.Edge()
        else:
            ValueError(f"Navegador {browser_name} no soportado")
            return None
        
        self._driver.maximize_window()
        return self.get_home_page( self._driver )
    
    # @method open
    # @decription It open the site and return the HTML page rela ted to the home page of the site,
    #               if a problem appears then retur a None value.
    # @return HtmlPage It is the reference a the home page of the site.
    def open( self ) -> HtmlPage:
        if( self.is_open ):
            return
        return self._launch( self._browser, self._URL )
        
    # @method close
    # @decription It close all instances of the browser of the driver. If the browser has been closed 
    #               without problem return True, but if a problem appears during the close process
    #               or if browser has been closed before, then return false.
    # @return bool It is true if the driver has been closed.
    def close(self) -> bool:
        if( self.is_open() ):
            self._driver.quit()
            self._is_open = False
        return False