from selenium.webdriver.common.by import By
from ..html_element import HtmlElement

# @class HRadioGroup
# @description It contains all methods to manage a group of radio buttons.
class HRadioGroup(HtmlElement):
    # @method __init__
    # @description Default constructor
    def __init__(self, driver, locator):
        super().__init__(driver, locator)

    # @method _get_radios
    # @description Internal helper to get all radio elements in the group.
    # @return list List of WebElements.
    def _get_radios(self):
        return self.wait_for_elements(self._get_locator())

    # @method _get_label_text
    # @description Internal helper to find the text associated with a radio button.
    def _get_label_text(self, radio):
        id_attr = radio.get_attribute("id")
        if id_attr:
            labels = self._driver.find_elements(By.XPATH, f"//label[@for='{id_attr}']")
            if labels:
                return labels[0].text
        # Fallback: check if it's wrapped in a label
        try:
            parent = radio.find_element(By.XPATH, "./parent::label")
            if parent:
                return parent.text
        except:
            pass
        return radio.get_attribute("value")

    # @method select_option
    # @description It selects the radio button whose label matches the text.
    def select_option(self, text):
        for radio in self._get_radios():
            if self._get_label_text(radio) == text:
                if not radio.is_selected():
                    radio.click()
                return

    # @method select_option_by_position
    # @description It selects the radio button at the specified index.
    def select_option_by_position(self, index):
        radios = self._get_radios()
        if 0 <= index < len(radios):
            if not radios[index].is_selected():
                radios[index].click()

    # @method get_selected_option
    # @description It returns the text of the currently selected radio.
    def get_selected_option(self):
        for radio in self._get_radios():
            if radio.is_selected():
                return self._get_label_text(radio)
        return ""

    # @method get_selected_option_index
    # @description It returns the index of the currently selected radio.
    def get_selected_option_index(self):
        radios = self._get_radios()
        for i in range(len(radios)):
            if radios[i].is_selected():
                return i
        return -1

    # @method get_selected_option_value
    # @description It returns the 'value' attribute of the selected radio.
    def get_selected_option_value(self):
        for radio in self._get_radios():
            if radio.is_selected():
                return radio.get_attribute("value")
        return ""

    # @method get_options
    # @description It returns a list of visible texts for all radio options.
    def get_options(self):
        return [self._get_label_text(r) for r in self._get_radios()]

    # @method get_option_values
    # @description It returns a list of 'value' attributes for all options.
    def get_option_values(self):
        return [r.get_attribute("value") for r in self._get_radios()]

    # @method get_option_value
    # @description It returns the value of a radio based on its visible text.
    def get_option_value(self, text):
        for radio in self._get_radios():
            if self._get_label_text(radio) == text:
                return radio.get_attribute("value")
        return ""

    # @method get_option_value_by_index
    # @description It returns the value of a radio based on its position.
    def get_option_value_by_index(self, index):
        radios = self._get_radios()
        if 0 <= index < len(radios):
            return radios[index].get_attribute("value")
        return ""

    # @method set_value
    # @description It sets the selection by text.
    def set_value(self, value):
        self.select_option(value)

    # @method get_value
    # @description It returns the selected option text.
    def get_value(self):
        return self.get_selected_option()
