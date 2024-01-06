import Data

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

from time import sleep # TODO remove
import re

from node import Node


class WebpageInteractor:

    def __init__(self):
        options = Options()
        options.add_experimental_option("excludeSwitches", ["enable-logging"])

        # from Wieser Bac paper, TODO check
        # options.add_argument(["−−disable−infobars"]);
        # options.add_argument(["−−disable−dev−shm−usage"]);
        # options.add_argument(["−−no−sandbox"]);
        # options.add_argument(["−−incognito"]);

        self.driver = webdriver.Chrome(options=options)
        self.reset()

    def reset(self):
        self.driver.get(Data.link)
        sleep(5)


    def build_page_info(self):
        print("currently on page " + self.driver.current_url)
        self.root = Node(self.driver, "root")
        self.root.analyze()

    def click_button(self, index):
        #TODO add support for iframes, for now only working on root node

        print("\ntrying to click button with index " + str(index) + " on page " + self.driver.current_url)

        # button with this index does not exist in current context
        if index >= len(self.root.buttons):
            print("button not found")
            return

        try:
            self.root.buttons[index].click()
        except Exception as e:
            print(type(e).__name__)
            return
        sleep(5)
        print("now on page " + self.driver.current_url)
        return self.driver.current_url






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
