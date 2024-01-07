import Util
from WebpageSUL import WebpageSUL

from aalpy.learning_algs import run_Lstar
from aalpy.oracles import WMethodEqOracle
from aalpy.oracles import StatePrefixEqOracle

# if chrome does not open, make sure that chromedriver.exe can get through the firewall!
def main():
    # instantiate the SUL
    sul = WebpageSUL()

    # define a equivalence oracle
    eq_oracle = StatePrefixEqOracle(Util.input_alphabet, sul, walks_per_state=10, walk_len=4) #TODO check settings

    # run the learning algorithm
    learned_model = run_Lstar(Util.input_alphabet, sul, eq_oracle, automaton_type='dfa')

    #close chrome
    sul.cleanup()

    learned_model.save()
    # learned_model.visualize()


if __name__ == "__main__":
    main()