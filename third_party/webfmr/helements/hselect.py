from selenium.webdriver.support.ui import Select
from ..html_element import HtmlElement

# @class HSelect
# @description It contains all methods to manage a select (dropdown) control.
class HSelect(HtmlElement):
    # @method __init__
    # @description Default constructor
    def __init__(self, driver, locator):
        super().__init__(driver, locator)

    # @method _get_select
    # @description Internal helper to get the Selenium Select object.
    # @return Select The selenium Select instance.
    def _get_select(self):
        return Select(self._me())

    # @method select_option
    # @description It selects the option with the specified visible text.
    # @param text str The visible text of the option.
    def select_option(self, text):
        self._get_select().select_by_visible_text(text)

    # @method select_option_by_position
    # @description It selects the option using its index (position).
    # @param index int The position of the option (starting from 0).
    def select_option_by_position(self, index):
        self._get_select().select_by_index(index)

    # @method get_selected_option
    # @description It returns the text of the currently selected option.
    # @return str The visible text of the selected option or "" if none.
    def get_selected_option(self):
        try:
            return self._get_select().first_selected_option.text
        except:
            return ""

    # @method get_selected_option_index
    # @description It returns the index of the currently selected option.
    # @return int The index of the selected option or -1 if none.
    def get_selected_option_index(self):
        try:
            selected = self._get_select().first_selected_option
            options = self._get_select().options
            return options.index(selected)
        except:
            return -1

    # @method get_selected_option_value
    # @description It returns the 'value' attribute of the currently selected option.
    # @return str The value of the selected option or "" if none.
    def get_selected_option_value(self):
        try:
            return self._get_select().first_selected_option.get_attribute("value")
        except:
            return ""

    # @method get_options
    # @description It returns a list of visible texts for all options.
    # @return list[str] List of option texts.
    def get_options(self):
        return [opt.text for opt in self._get_select().options]

    # @method get_option_values
    # @description It returns a list of 'value' attributes for all options.
    # @return list[str] List of option values.
    def get_option_values(self):
        return [opt.get_attribute("value") for opt in self._get_select().options]

    # @method get_option_value
    # @description It returns the 'value' attribute of an option based on its visible text.
    # @param text str The visible text to search for.
    # @return str The value of the option or "" if not found.
    def get_option_value(self, text):
        for opt in self._get_select().options:
            if opt.text == text:
                return opt.get_attribute("value")
        return ""

    # @method get_option_value_by_index
    # @description It returns the 'value' attribute of an option based on its index.
    # @param index int The position of the option.
    # @return str The value of the option or "" if not found.
    def get_option_value_by_index(self, index):
        try:
            return self._get_select().options[index].get_attribute("value")
        except:
            return ""

    # @method set_value
    # @description It sets the value of the select by selecting an option by text.
    # @param value str The text of the option to select.
    def set_value(self, value):
        self.select_option(value)

    # @method get_value
    # @description It returns the currently selected option text.
    # @return str The visible text of the selection.
    def get_value(self):
        return self.get_selected_option()
