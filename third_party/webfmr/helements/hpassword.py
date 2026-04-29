from .hinput import HInput

# @class HPassword
# @description It contains all method to manage a password input control.
class HPassword(HInput):
    # @method __init__
    # @description Default constructor
    def __init__(self, driver, locator):
        super().__init__(driver, locator)
