from .hinput import HInput

# @class HTextArea
# @description It contains all method to manage a textarea control.
class HTextArea(HInput):
    # @method __init__
    # @description Default constructor
    def __init__(self, driver, locator):
        super().__init__(driver, locator)
