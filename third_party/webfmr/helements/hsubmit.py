from .hbutton import HButton

# @class HSubmit
# @description It contains all method to manage a submit button control.
class HSubmit(HButton):
    # @method __init__
    # @description Default constructor
    def __init__(self, driver, locator):
        super().__init__(driver, locator)
    
    # @method submit
    # @description It perform a submit action over the element.
    def submit(self):
        self._me().submit()
