from .html_base import HtmlBase
# @class HtmlElement
# @description It contain the implementation of the 
class HtmlElement(HtmlBase):
    # @method __init__
    # @description It is the default constructor.
    def __init__(self, driver, locator):
        super().__init__(driver)
        self._locator = locator
    # @method click
    # @description It made a click pve the element.
    def click(self):
        self._me().click()
    # @method type
    # @description It send a text to the html element.
    def type(self, text):
        pass
    # @method set_value
    # @description It set a value to the element, in this level it does nothing.
    def set_value(self, value):
        pass
    # @method get_value
    # @description It return the value of the element, in this level it return the text.
    # @return str It is the value of the element.
    def get_value(self):
        return self.get_text()
    # @method get_text
    # @deescription It return the text of the element.
    # @return str It is the text of the html elemlent.
    def get_text(self):
        return self.find().text