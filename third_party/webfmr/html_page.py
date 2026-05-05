from .html_base import HtmlBase

# @class HtmlPage
# @description It class contain all teh methods related to the interaction with a Html page.
class HtmlPage(HtmlBase):

    #@method __init__
    #@description It is the default constructor
    def __init__(self, driver = None, url=""):
        super().__init__(driver)
        self.url = url

    # @method close
    # @decription It close the current instance of the page
    # @return It is true if the driver has been closed.
    def close(self):
        self._driver.close()

    # @method is_this_page
    # @description It check if the current page is this page.
    # @return bool It is True if the current page is this page, False otherwise.
    def is_this_page(self):
        return False