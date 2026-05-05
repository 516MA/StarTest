from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .html_page import HtmlPage

# @class 
# @decription 
# @param
# @return 
class HtmlSite:
    BROWSER_FIREFOX = "firefox" # It is the specification to use 
    BROWSER_CHROME = "chrome"
    BROWSER_EDGE = "edge"

    ####################### STATIC METHODS #######################
    @staticmethod
    def wait_until_page_loaded(driver: WebDriver, timeout_segundos: int = 30) -> bool:
        try:
            WebDriverWait(driver, timeout_segundos).until(
                lambda d: d.execute_script("return document.readyState") == "complete"
            )
            print("[INFO] Página cargada y lista.")
            return True
        except Exception as e:
            print(f"[ERROR] Fallo al esperar la carga de la página. Error: {e}")
            return False

    ####################### PRIVATE METHODS #######################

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
    def get_home_page(self):
        return HtmlPage( self._driver )
    # @method _get_chrome_options
    # @description It returns the chrome options for the driver.
    # @return ChromeOptions It is the chrome options for the driver.    
    def _get_chrome_options(self):
        options = webdriver.ChromeOptions()
        options.add_experimental_option("excludeSwitches", ["enable-logging"])
        options.add_argument("--log-level=3")  # Suprime errores de nivel info/warning
        options.add_argument("--user-data-dir=C:/selenium_profile") # este tes para crear un perfil de usuario con selenium para chrome
        
        #if( EXECUTION_SILENT_MODE ):
        #    info("SILENT MODE ACTIVE")
        #    options.add_argument("--headless=new") # Esto es para una ejecución oculta


        #options.add_argument("--headless=false")# headless mode (new headless for recent Chrome)
        #options.add_argument("--disable-gpu")
        #options.add_argument("--no-sandbox")
        #options.add_argument("--disable-dev-shm-usage")
        #options.add_argument("--blink-settings=imagesEnabled=false") # optional: no images
        #options.add_argument("--log-level=3") # reduce chrome logging
        #options.add_experimental_option("excludeSwitches", ["enable-logging"]) # suppress some logs
        #options.add_experimental_option("useAutomationExtension", False)

        return options
    # @method _get_firefox_options
    # @description It returns the firefox options for the driver.
    # @return FirefoxOptions It is the firefox options for the driver.    
    def _get_firefox_options(self):
        options = webdriver.FirefoxOptions()
        options.headless = True
        options.set_preference("dom.ipc.plugins.enabled", False)
        options.set_preference("permissions.default.image", 2)
        return options
    
    # @method _get_edge_options
    # @description It returns the edge options for the driver.
    # @return EdgeOptions It is the edge options for the driver.    
    def _get_edge_options(self):
        options = webdriver.EdgeOptions()
        options.add_argument('--headless=new')
        return options

    # @method _launch
    # @decription It launch the specified browser using the spcified URL, if a problem
    #              occurs then return False.
    # @return bool It is true if the browser has been launched.
    def _launch(self ):

        print(f"[INFO] Launching browser {self._browser} with URL {self._URL}")
        if self._browser == "chrome":
            options = self._get_chrome_options()
            self._driver = webdriver.Chrome(
                service=Service( ChromeDriverManager().install() ), 
                options=options
                )
        elif self._browser == "firefox":
            options = self._get_firefox_options()
            self._driver = webdriver.Firefox(options=options)
        elif self._browser == "edge":
            options = webdriver.EdgeOptions()
            options.add_argument('--headless=new')
            self._driver = webdriver.Edge(options=options)
        else:
            print(f"ERROR: Navegador {self._browser} no soportado")
            return False
        
        self._driver.maximize_window()
        self._is_open = True
        return True
    # @method goto
    # @decription It goes to the specified URL.
    # @param url str It is the URL to go to.
    def goto(self, url:str) -> bool:
        self._driver.get( url )
        if( not HtmlSite.wait_until_page_loaded(self._driver) ):
            print(f"[ERROR] (webSite - goto) It is mot possible load the page {url}.")
        else:
            print(f"[INFO] URL {url} loaded successfully"  )
            return True
        return False
    # @method open
    # @decription It open the site and return the HTML page rela ted to the home page of the site,
    #               if a problem appears then retur a None value.
    # @return HtmlPage It is the reference a the home page of the site.
    def open( self ) -> HtmlPage:
        if( not self.is_open() ):
            if( self._launch() ):
                self.goto( self._URL )
                return True
            else:
                return False
        else:
            print(f"[WARNING] Browser is already open {self._URL}")
        return True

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