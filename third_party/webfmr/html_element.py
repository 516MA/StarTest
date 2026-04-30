from selenium.webdriver.common.by import By
from .html_base import HtmlBase
from src.tools.strategies
# @class HtmlElement
# @description It contains the implementation of web element interactions with dynamic locator fallback.
class HtmlElement(HtmlBase):
    
    # @method __init__
    # @description Default constructor. Supports various locator formats (tuple or dictionary).
    # @param driver WebDriver The selenium driver instance.
    # @param locator any The locator definition (tuple or dictionary).
    def __init__(self, driver, locator=None):
        # Support for different constructor patterns:
        # 1. HtmlElement(driver, (By.ID, "val"))
        # 2. HtmlElement(driver, {"id": "val", "XPath": "..."})
        # 3. HtmlElement(By.ID, "val") -> Legacy/current usage
        
        self._working_locator = None # Cache for the working locator
        
        if locator is None:
            # Case 4 (potential): only one arg, assuming it's the locator dict/tuple
            self._locator = driver
            super().__init__(None)
        elif isinstance(driver, str) and not isinstance(locator, (dict, tuple)):
            # Legacy usage: driver is actually the 'By' type, locator is the value
            self._locator = (driver, locator)
            super().__init__(None)
        else:
            super().__init__(driver)
            self._locator = locator

    # @method _get_strategies
    # @description Returns the list of supported strategies in priority order.
    # @return list A list of tuples containing strategy names and Selenium By constants.
    def _get_strategies(self):
        """Returns the list of supported strategies in priority order."""
        return [
            ("id", By.ID),
            ("name", By.NAME),
            ("class", By.CLASS_NAME),
            ("tag", By.TAG_NAME),
            ("CSS", By.CSS_SELECTOR),
            ("XPath", By.XPATH)
        ]

    # @method _find_working_element
    # @description Iterates through available locators in the dictionary until one works.
    # @param wait_func function The waiting function to be applied (e.g., wait_for_element).
    # @return WebElement The found web element.
    def _find_working_element(self, wait_func):
        """
        Iterates through available locators in the dictionary until one works.
        If a working locator is already cached, tries that first.
        """
        # If it's not a dictionary, use the standard locator
        if not isinstance(self._locator, dict):
            return wait_func(self._locator)

        # Try cached locator first for performance
        if self._working_locator:
            try:
                return wait_func(self._working_locator)
            except:
                self._working_locator = None # Reset if it no longer works

        # Iterate through strategies in priority order
        last_exception = None
        for key, strategy in self._get_strategies():
            if key in self._locator:
                try:
                    loc = (strategy, self._locator[key])
                    element = wait_func(loc)
                    self._working_locator = loc # Cache the successful one
                    return element
                except Exception as e:
                    last_exception = e
                    continue
        
        # If no locator worked, raise the last exception
        if last_exception:
            raise last_exception
        raise Exception(f"No valid locators found in: {self._locator}")

    # @method find
    # @description Search for an element in the current view using multiple filter fallback.
    # @return WebElement The found web element.
    def find(self):
        return self._find_working_element(self.wait_for_element)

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