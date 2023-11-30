from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from time import sleep # TODO remove
import re

from node import Node


class WebpageInteractor:

    def __init__(self, link):
        options = Options()
        options.add_experimental_option("excludeSwitches", ["enable-logging"])

        # from Wieser Bac paper, TODO check
        # options.add_argument(["−−disable−infobars"]);
        # options.add_argument(["−−disable−dev−shm−usage"]);
        # options.add_argument(["−−no−sandbox"]);
        # options.add_argument(["−−incognito"]);

        self.driver = webdriver.Chrome(options=options)
        self.driver.get(link)

        sleep(5)  # TODO use webdriver wait command instead


    def build_page_info(self):
        print(self.driver.current_url)
        self.root = Node(self.driver, "root")
        self.root.analyze()
        print("\n")

    def click_button(self, index):
        #TODO add support for multiple iframes

        print("trying to click button with index " + str(index) + " on page " + self.driver.current_url)

        # button with this index does not exist in current context
        if index >= len(self.root.buttons):
            print("button not found")
            return

        try:
            self.root.buttons[index].click()
            print("clicked " +  self.root.buttons[index].get_attribute("class") + " " + self.root.buttons[index].get_attribute("id"))
        except Exception as e:
            try:
                print(type(e).__name__ + ": " + self.root.buttons[index].get_attribute("class") + " " + self.root.buttons[index].get_attribute("id"))
            except:
                print(type(e).__name__)
            return
        sleep(5)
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
