import Util
from ElementType import ElementType
from WebpageInteractor import WebpageInteractor

from aalpy.base import SUL


class WebpageSUL(SUL):

    def __init__(self):
        Util.logger.info("\nINIT\n----------------")
        super().__init__()
        self.wi = WebpageInteractor()
        self.walk_counter = 0

    def pre(self):
        Util.logger.info("PRE walk " + str(self.walk_counter))
        self.walk_counter += 1

    def post(self):
        Util.logger.info("\nPOST\n----------------")
        self.wi.reset()

    def step(self, letter_string):
        Util.logger.info("\nSTEP")

        if letter_string is None:
            Util.logger.info("this is an empty input letter, input alphabet array has not been filled completely")
            return self.wi.get_current_url()

        # self.wi.build_page_info() this is old, needed?

        letter = Util.convert_letter_string_to_letter_object(letter_string)

        if letter.url != self.wi.get_current_url():
            Util.logger.info("element to interact with is on page " + letter.url + ", currently on page " + self.wi.get_current_url())
            return self.wi.get_current_url()

        if letter.type is ElementType.BUTTON:
            self.wi.click_button(letter)
            return self.wi.get_current_url()

        return self.wi.get_current_url()

    def cleanup(self):
        self.wi.driver.quit()

