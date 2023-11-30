from aalpy.base import SUL
from aalpy.learning_algs import run_Lstar
from aalpy.oracles import WMethodEqOracle

from selenium_webpage_interface import WebpageInteractor

import re


link = "https://ki-re-ru.github.io/"

class WebpageSUL(SUL):

    def __init__(self):
        print("\nINIT")
        super().__init__()

    def pre(self):
        print("\nPRE")
        self.wi = WebpageInteractor(link)

    def post(self):
        print("\nPOST")
        self.wi.driver.quit()

    def step(self, letter):
        if letter is not None:
            print("\nSTEP")
            self.wi.build_page_info() # TODO analyzing beforehand leads to StaleElementReferenceException, maybe only collect the ids?

            if re.search("button", letter) is not None:
                index = int(re.split("_", letter)[1])
                return self.wi.click_button(index)

# instantiate the SUL
sul = WebpageSUL()

# define the input alphabet
types = ["button"]
max_nr = 3
alphabet = []
for type in types:
    counter = 0
    while counter < max_nr:
        string = type + "_" + str(counter)
        alphabet.append(string)
        counter += 1

# define a equivalence oracle
eq_oracle = WMethodEqOracle(alphabet, sul, max_number_of_states=500, shuffle_test_set=True)

# run the learning algorithm
learned_model = run_Lstar(alphabet, sul, eq_oracle, automaton_type='dfa')

# visualize the automaton
learned_model.visualize()


