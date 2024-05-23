import Util

from selenium.webdriver.common.by import By


# currently not used, placeholder to be used for recursive iframe support
class Node:

    def __init__(self, driver, name):

        self.driver = driver

        self.name = name

        self.buttons = [] # TODO buttons that lead somewhere are inside a hyperlink
        self.inputs = []
        self.selects = []
        self.hyperlinks = []
        # self.maps = [] # maps are only the container for areas
        self.areas = []
        # self.options = [] # options are part of the select
        self.dialogs = []
        self.iframes = []

        self.url = self.driver.current_url

    def analyze(self):
        Util.logger.info("\nanalyzing node " + self.name)
        # self.get_inputs()
        self.get_buttons()
        # self.get_selects()
        # self.get_hyperlinks()
        # self.get_areas()
        # self.get_dialogs()
        # self.get_iframes()

    def get_buttons(self):
        self.buttons = self.driver.find_elements(By.TAG_NAME, "button")

        if len(self.buttons) > 0:
            Util.logger.info(str(len(self.buttons)) + " buttons found")

    def get_inputs(self):
        self.inputs = self.driver.find_elements(By.TAG_NAME, "input")
        if len(self.inputs) > 0:
            Util.logger.info(str(len(self.inputs)) + " inputs found")

    def get_selects(self):
        self.selects = self.driver.find_elements(By.TAG_NAME, "select")
        if len(self.selects) > 0:
            Util.logger.info(str(len(self.selects)) + " selects found")

    def get_hyperlinks(self):
        self.hyperlinks = self.driver.find_elements(By.TAG_NAME, "a")
        if len(self.hyperlinks) > 0:
            Util.logger.info(str(len(self.hyperlinks)) + " hyperlinks found")

    def get_areas(self):
        self.areas = self.driver.find_elements(By.TAG_NAME, "area")
        if len(self.areas) > 0:
            Util.logger.info(str(len(self.areas)) + " areas found")

    def get_iframes(self):
        self.iframes = self.driver.find_elements(By.TAG_NAME, "iframe")
        if len(self.iframes) > 0:
            Util.logger.info(str(len(self.iframes)) + " iframes found")
        i = 0
        for frame_element in self.iframes:
            try:
                self.driver.switch_to.frame(frame_element)
                new_node = Node(self.driver, self.name + "." + str(i))
                new_node.analyze()
                i = i + 1
                self.driver.switch_to.default_content()
            except:
                Util.logger.warning("\nnode "  + self.name + "." + str(i) + " iframe element error")
        #TODO add support for frame (deprecated)?

    def get_dialogs(self):
        self.dialogs = self.driver.find_elements(By.TAG_NAME, "dialog")
        if len(self.dialogs) > 0:
            Util.logger.info(str(len(self.dialogs)) + " dialogs found")
        # TODO add support for modal dialogs?

    # TODO add support for scripts?
    # TODO add support for templates?