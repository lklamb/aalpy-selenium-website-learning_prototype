import Settings
import Util
from Node import Node
from Letter import Letter
from ElementType import ElementType

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


class WebpageInteractor:

    def __init__(self):

        self.root = None

        options = Options()
        options.add_experimental_option("excludeSwitches", ["enable-logging"])

        # from Wieser Bac paper, TODO check
        # options.add_argument(["−−disable−infobars"]);
        # options.add_argument(["−−disable−dev−shm−usage"]);
        # options.add_argument(["−−no−sandbox"]);
        # options.add_argument(["−−incognito"]);

        self.driver = webdriver.Chrome(options=options)
        self.driver.implicitly_wait(5)

        self.set_hardcoded_input_alphabet()

        self.reset()

    def set_hardcoded_input_alphabet(self):

        for url in Settings.urls:
            self.driver.get(url)

            buttons = self.driver.find_elements(By.TAG_NAME, "button")

            for button_index, button in enumerate(buttons):
                try:
                    name = button.accessible_name
                    # remove all occurrences of the delimiter that will be used internally
                    name = name.replace(Util.delimiter_for_letter, "")
                except:
                    name = None
                letter = Letter(url, ElementType.BUTTON, button_index, name)

                Util.input_alphabet.append(letter.get_letter_string())

                # if Util.input_alphabet_counter < Settings.max_size_input_alphabet:
                    # Util.input_alphabet[Util.input_alphabet_counter] = letter.get_letter_string()
                    # Util.input_alphabet_counter += 1

    def reset(self):
        self.driver.delete_all_cookies()
        self.driver.get(Settings.link)

    def get_current_url(self):
        return self.driver.current_url

    def build_page_info(self):
        Util.logger.info("currently on page " + self.driver.current_url)
        self.root = Node(self.driver, "root")
        self.root.analyze()

    def click_button(self, letter):
        #  TODO add support for iframes, for now only working on root node
        Util.logger.info("trying to click button with index " + str(letter.index) + " on page " + letter.url)

        try:
            buttons = self.driver.find_elements(By.TAG_NAME, "button")
            if buttons[letter.index].is_enabled:
                buttons[letter.index].click()
        except Exception as e:
            Util.logger.warning(type(e).__name__)
            return
        Util.logger.info("now on page " + self.driver.current_url)
        return

