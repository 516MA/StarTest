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
