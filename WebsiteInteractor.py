import Settings
import Util
from Letter import Letter
from ElementType import ElementType

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


class WebpageInteractor:

    def __init__(self):

        options = Options()
        options.add_experimental_option("excludeSwitches", ["enable-logging"])

        self.driver = webdriver.Chrome(options=options)
        self.driver.implicitly_wait(5)

        self.generate_input_alphabet()

        self.reset()

    def generate_input_alphabet(self):
        for url in Settings.urls_in_scope:
            self.driver.get(url)
            buttons = self.driver.find_elements(By.TAG_NAME, "button")
            # TODO add support for other interactive elements
            # TODO add support for finding elements in iframes
            for button_index, button in enumerate(buttons):
                try:
                    name = button.accessible_name
                    # remove all occurrences of the delimiter that will be used internally
                    name = name.replace(Util.delimiter_for_letter, "")
                except:
                    name = None
                letter = Letter(url, ElementType.BUTTON, button_index, name)
                Util.input_alphabet.append(letter.get_letter_string())

    def reset(self):
        self.driver.delete_all_cookies()
        self.driver.get(Settings.initial_url)

    def get_current_url(self):
        return self.driver.current_url

    def click_button(self, letter):
        #  TODO add support for iframes, for now only working on root node
        Util.logger.info("trying to click button with index " + str(letter.index) + " on page " + letter.url)

        try:
            buttons = self.driver.find_elements(By.TAG_NAME, "button")
            if buttons[letter.index].is_enabled:
                buttons[letter.index].click()
        except Exception as e:
            Util.logger.error(type(e).__name__)
            assert False
        Util.logger.info("now on page " + self.driver.current_url)
        return

