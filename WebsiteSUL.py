import Util
from ElementType import ElementType
from WebsiteInteractor import WebpageInteractor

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
        self.wi.reset()

    def post(self):
        Util.logger.info("\nPOST\n----------------")

    def step(self, letter_string):
        Util.logger.info("\nSTEP")

        if letter_string is None:
            Util.logger.error("ERROR: empty input letter")
            assert False

        letter = Util.convert_letter_string_to_letter_object(letter_string)

        if letter.url != self.wi.get_current_url():
            Util.logger.info("element to interact with is on page " + letter.url + ", currently on page "
                             + self.wi.get_current_url())
            return self.wi.get_current_url()

        match letter.type:
            case ElementType.BUTTON:
                self.wi.click_button(letter)
                return self.wi.get_current_url()
            # TODO add handling for other interactive elements

        Util.logger.error("ERROR: input letter not handled")
        assert False

    def cleanup(self):
        self.wi.driver.quit()

