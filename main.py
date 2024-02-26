from aalpy.learning_algs import run_Lstar
from aalpy.oracles import StatePrefixEqOracle

import Settings
import Util
from WebpageSUL import WebpageSUL


# if chrome does not open, make sure that chromedriver.exe can get through the firewall!
def main():

    Util.init_logging(Settings.logging_level)

    # instantiate the SUL
    sul = WebpageSUL()

    # define a equivalence oracle
    eq_oracle = StatePrefixEqOracle(Util.input_alphabet, sul, walks_per_state=100, walk_len=20)  # TODO check settings

    # run the learning algorithm
    learned_model = run_Lstar(Util.input_alphabet, sul, eq_oracle, automaton_type='mealy', cache_and_non_det_check=True, print_level=2)

    # close chrome
    sul.cleanup()

    learned_model.save()
    learned_model.visualize(display_same_state_transitions=False)


if __name__ == "__main__":
    main()
