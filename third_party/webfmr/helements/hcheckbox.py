from ..html_element import HtmlElement

# @class HCheckbox
# @description It contains all methods to manage a checkbox control.
class HCheckbox(HtmlElement):
    # @method __init__
    # @description Default constructor
    def __init__(self, driver, locator):
        super().__init__(driver, locator)

    # @method is_checked
    # @description It returns the current state of the checkbox.
    # @return bool True if checked, False otherwise.
    def is_checked(self):
        return self._me().is_selected()

    # @method check
    # @description It checks the checkbox if it is not already checked.
    def check(self):
        if not self.is_checked():
            self.click()

    # @method uncheck
    # @description It unchecks the checkbox if it is currently checked.
    def uncheck(self):
        if self.is_checked():
            self.click()

    # @method set_value
    # @description It sets the state of the checkbox based on the provided value.
    # @param value bool|str The desired state (True/"true" to check, False/"false" to uncheck).
    def set_value(self, value):
        # Convert string values to boolean if necessary
        if isinstance(value, str):
            value = value.lower() in ("true", "on", "1", "yes")
        
        if value:
            self.check()
        else:
            self.uncheck()

    # @method get_value
    # @description It returns the state of the checkbox as a string.
    # @return str "true" if checked, "false" otherwise.
    def get_value(self):
        return "true" if self.is_checked() else "false"
