from ..html_element import HtmlElement

# @class HLabel
# @description It contains all method to manage a label or text control.
class HLabel(HtmlElement):
    # @method __init__
    # @description Default constructor
    def __init__(self, driver, locator):
        super().__init__(driver, locator)
