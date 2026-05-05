from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# @Class HtmlBase
# @description It is the base of all Html elements, it class contains the base function to be 
#               applied to the elemenst.
class HtmlBase:
    # @method __init__
    # @description It is the default constructor.
    def __init__(self, driver, timeout=10):
        self._driver = driver
        self._wait = WebDriverWait(driver, timeout)
        # It is the loscator of the element in the web page
        self._locator = None
    # @method wait_for_element
    # @description It wait until a element appears in the view.
    def wait_for_element(self, locator):
        return self._wait.until(EC.presence_of_element_located(locator))

    # @method wait_for_clickable
    # @description It wait until an element is enabeld of availabler to interact with it.
    # @param locator tuple The locator of the element to wait for, it contains the struture (By.LOCATOR, "FILTER").
    # @return WebElement The found web element.
    def wait_for_clickable(self, locator):
        return self._wait.until(EC.element_to_be_clickable(locator))

    # @method wait_for_elements
    # @description It wait until all elements of a collection appear in the view.
    # @param locator tuple The locator of the element to wait for, it contains the struture (By.LOCATOR, "FILTER").
    # @return WebElement The found web element.
    def wait_for_elements(self, locator):
        return self._wait.until(EC.presence_of_all_elements_located(locator))

    # @method _get_locator
    # @description It return the locactor of the current element
    def _get_locator(self):
        return self._locator
    # @method find
    # @description It search a element in the current view.
    def find(self):
        return self.wait_for_element(self._locator)
    # @method _me
    # @description It is the reference to the current object.
    def _me(self):
        return self.wait_for_clickable(self._get_locator())
