import Data
from WebpageSUL import WebpageSUL

from aalpy.learning_algs import run_Lstar
from aalpy.oracles import WMethodEqOracle

# if chrome does not open, make sure that chromedriver.exe can get through the firewall!
def main():
    # instantiate the SUL
    sul = WebpageSUL()

    # define the input alphabet
    types = ["button"]
    max_nr = 3
    for type in types:
        counter = 0
        while counter < max_nr:
            string = type + "_" + str(counter)
            Data.input_alphabet.append(string)
            counter += 1

    # define a equivalence oracle
    eq_oracle = WMethodEqOracle(Data.input_alphabet, sul, max_number_of_states=500, shuffle_test_set=True)

    # run the learning algorithm
    learned_model = run_Lstar(Data.input_alphabet, sul, eq_oracle, automaton_type='dfa')

    # visualize the automaton
    learned_model.visualize()


if __name__ == "__main__":
    main()