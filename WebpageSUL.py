from WebpageInteractor import WebpageInteractor

from aalpy.base import SUL
import re



class WebpageSUL(SUL):

    def __init__(self):
        print("\nINIT\n----------------")
        super().__init__()
        self.wi = WebpageInteractor()

    def pre(self):
        print("\nPRE")

    def post(self):
        self.wi.reset()
        print("\nPOST\n----------------")
        # self.wi.driver.quit()

    def step(self, letter):
        if letter is not None:
            print("\nSTEP")
            self.wi.build_page_info()

            if re.search("button", letter) is not None:
                index = int(re.split("_", letter)[1])
                return self.wi.click_button(index)
