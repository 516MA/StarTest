from ..html_element import HtmlElement

# @class HInput
# @description It contains all method to manage a input control.
class HInput(HtmlElement):
    # @method __init__
    # @description Default constructor
    def __init__(self, driver, locator):
        super().__init__(driver, locator)

    # @method type
    # @description It send a text to the html element.
    def _type(self, text):
        el = self.find()
        el.clear()
        el.send_keys(text)

    # @method set_value
    # @description It set the value to the input using type.
    def set_value(self, value):
        self._type(value)

    # @method get_text
    # @description It return the value attribute of the input.
    # @return str It is the value of the html element.
    def get_text(self):
        return self._me().get_attribute("value")
