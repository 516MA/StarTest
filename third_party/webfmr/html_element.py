import os
from selenium.webdriver.common.by import By
from .html_base import HtmlBase
from src.tools.strdata.jsonmanager import JsonManager

# @class HtmlElement
# @description It contains the implementation of web element interactions with dynamic locator fallback.
class HtmlElement(HtmlBase):
    
    # @method __init__
    # @description Default constructor. Supports various locator formats (tuple or dictionary).
    # @param driver WebDriver The selenium driver instance.
    # @param locator JsonManager The locators definition or the string of the json file where the locators are defined.
    def __init__(self, driver, locators=None):
        super().__init__(driver)
        self._working_locators = None # Cache for the working locator
        
        if locators is None:
            # Case 4 (potential): only one arg, assuming it's the locator dict/tuple
            self._locators = JsonManager()
            return
        if isinstance(locators, JsonManager):
            # Legacy usage: driver is actually the 'By' type, locator is the value
            self._locators = locators
            return
        if isinstance(locators, str):
            # It is if the locator is a string or refrence a json file to load the locators.
            self._locators = JsonManager()
            self._locators.load( locators )
    # @method set_locators
    # @description It allows to set a new locator for the element.
    # @param locators JsonManager The locators definition or the string of the json file where the locators are defined.    
    def set_locators(self, locators):
        self._locators = locators
    # @method load_locators
    # @description It loads the locators from a json file.
    # @param locators str The string of the json file where the locators are defined.    
    def load_locators(self, locators):
        if( self._locators is None):
            self._locators = JsonManager()
        self._locators.load( locators )
    # @method _get_strategies
    # @description Returns the list of supported strategies in priority order.
    # @return list A list of tuples containing strategy names and Selenium By constants.
    def _get_strategies(self):
        """Returns the list of supported strategies in priority order."""
        return {
            "id": By.ID,
            "name": By.NAME,
            "class": By.CLASS_NAME,
            "tag": By.TAG_NAME,
            "css": By.CSS_SELECTOR,
            "xpath": By.XPATH
        }
    # @method _find_working_element
    # @description Iterates through available locators in the dictionary until one works.
    # @param wait_func function The waiting function to be applied (e.g., wait_for_element).
    # @return WebElement The found web element.
    def _find_working_element(self, wait_func):
        
        # Try cached locator first for performance
        if self._working_locators:
            try:
                return wait_func(self._working_locators)
            except:
                self._working_locators = None # Reset if it no longer works
        # Try all locators until one works
        locators_names = self._locators.keys()
        for locator_name in locators_names:
            locator_name = locator_name.lower()
            # Iterate through strategies in priority order
            last_exception = None

            strategy = self._get_strategies().get(locator_name)
            if strategy:
                try:
                    # Get the filter according to the current locator and strategy
                    loc = (strategy, self._locators.get(locator_name))
                    element = wait_func(loc)
                    self._working_locators = loc # Cache the successful one
                    # If an element was found, return it
                    if element:
                        print(f"Element found {locator_name} with { self._locators.get(locator_name) } ")
                        return element
                except Exception as e:
                    print("Element not found with " + locator_name + " error: " + str(e))
                    last_exception = e
                    continue
        return None
    # @method find
    # @description Search for an element in the current view using multiple filter fallback.
    # @return WebElement The found web element.
    def find(self):
        return self._find_working_element(self.wait_for_element)
    # @method exists
    # @description Checks if the element exists in the current page.
    # @return bool True if the element exists, False otherwise.
    def exists(self):
        """Returns True if the element is present in the DOM, False otherwise."""
        try:
            self.find()
            return True
        except:
            return False
    # @method _me
    # @description Returns the clickable reference to the current object.
    # @return WebElement The clickable web element.
    def _me(self):
        return self._find_working_element(self.wait_for_clickable)
    # @method click
    # @description Performs a click over the element.
    def click(self):
        self._me().click()
    # @method type
    # @description Sends text to the HTML element.
    # @param text str The text to send.
    def type(self, text):
        pass
    # @method set_value
    # @description Sets a value to the element.
    # @param value any The value to set.
    def set_value(self, value):
        pass
    # @method get_value
    # @description Returns the value of the element.
    # @return str The value of the element.
    def get_value(self):
        return self.get_text()
    # @method get_text
    # @description Returns the text content of the element.
    # @return str The text of the HTML element.
    def get_text(self):
        return self.find().text