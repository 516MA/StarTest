from .html_element import HtmlElement
# @class HtmlView
# @description It contains the methods to interact with the views of the page.
class HtmlView(HtmlElement):
    # @method __init__
    # @description Default constructor.   
    def __init__(self, driver):
        super().__init__(driver)

