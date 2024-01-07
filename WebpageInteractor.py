import Util
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

# from time import sleep

from Node import Node
from Letter import Letter
from ElementType import ElementType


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
        urls = ["https://ki-re-ru.github.io/", "https://example.com/", "https://ki-re-ru.github.io/page1.html", "https://ki-re-ru.github.io/page2.html"]
        for url in urls:
            self.driver.get(url)
            # sleep(5)
            buttons = self.driver.find_elements(By.TAG_NAME, "button")

            for button_index, button in enumerate(buttons):
                try:
                    name = button.accessible_name
                except:
                    name = None
                letter = Letter(url, ElementType.BUTTON, button_index, name)
                if Util.input_alphabet_counter < Util.max_size_input_alphabet:
                    Util.input_alphabet[Util.input_alphabet_counter] = letter.get_letter_string()
                    Util.input_alphabet_counter += 1

    def reset(self):
        self.driver.get(Util.link)
        # sleep(5)

    def get_current_url(self):
        return self.driver.current_url

    def build_page_info(self):
        print("currently on page " + self.driver.current_url)
        self.root = Node(self.driver, "root")
        self.root.analyze()

    def click_button(self, letter):
        #TODO add support for iframes, for now only working on root node

        print("\ntrying to click button with index " + str(letter.index) + " on page " + letter.url)

        try:
            buttons = self.driver.find_elements(By.TAG_NAME, "button")
            buttons[letter.index].click()
        except Exception as e:
            print(type(e).__name__)
            return
        # sleep(5)
        print("now on page " + self.driver.current_url)
        return







# wi = WebpageInteractor("https://www.saucedemo.com/")
"""wi = WebpageInteractor("https://www.saucedemo.com/")
wi.get_inputs()
wi.get_buttons()
wi.get_selects()
wi.get_hyperlinks()
wi.get_clickable_areas()
wi.driver.find_element(By.ID, "user-name").send_keys("standard_user")
wi.driver.find_element(By.ID, "password").send_keys("secret_sauce")
wi.driver.find_element(By.ID, "login-button").click()"""
