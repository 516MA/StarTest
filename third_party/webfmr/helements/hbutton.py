from ..html_element import HtmlElement

# @class HButton
# @description It contains all method to manage a button control.
class HButton(HtmlElement):
    # @method __init__
    # @description Default constructor
    def __init__(self, driver, locator):
        super().__init__(driver, locator)
