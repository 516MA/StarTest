from .html_base import HtmlBase
# @class HtmlElement
# @description It contain the implementation of the 
class HtmlElement(HtmlBase):
    # @method __init__
    # @description It is the default constructor.
    def __init__(self, driver, locator):
        super().__init__(driver)
        self.locator = locator
    # @method find
    # @description It search a element in the current view.
    def find(self):
        return self.wait_for_element(self.locator)
    # @method click
    # @description It made a click pve the element.
    def click(self):
        self.wait_for_clickable(self.locator).click()
    # @method type
    # @description It send a text tot he html element.
    def type(self, text):
        el = self.find()
        el.clear()
        el.send_keys(text)
    # @method get_text
    # @deescription It return the text of the element.
    # @return str It is the text of the html elemlent.
    def get_text(self):
        return self.find().text