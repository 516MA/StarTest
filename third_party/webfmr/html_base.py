from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# @Class HtmlBase
# @description It is the base of all Html elements, it class contains the base function to be 
#               applied to the elemenst.
class HtmlBase:
    # @method __init__
    # @description It is the default constructor.
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
    # @method wait_for_element
    # @description It wait until a element appears in the view.
    def wait_for_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    # @method wait_for_clickable
    # @description It wait until an element is enabeld of availabler to interact with it.
    def wait_for_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))