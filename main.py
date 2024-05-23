from aalpy.learning_algs import run_Lstar
from aalpy.oracles import StatePrefixEqOracle, RandomWalkEqOracle

import Settings
import Util
from WebsiteSUL import WebpageSUL
from EqOracleType import EqOracleType


# if chrome does not open, make sure that chromedriver.exe can get through the firewall!
def main():

    # initialize logger
    Util.init_logging(Settings.logging_level)

    # instantiate the SUL
    sul = WebpageSUL()

    # instantiate equivalence oracle
    eq_oracle = None
    match Settings.equivalence_oracle:
        case EqOracleType.STATE_PREFIX:
            eq_oracle = StatePrefixEqOracle(Util.input_alphabet, sul, walks_per_state=Settings.walks_per_state,
                                            walk_len=Settings.walk_len, depth_first=Settings.depth_first)
        case EqOracleType.RANDOM_WALK:
            eq_oracle = RandomWalkEqOracle(Util.input_alphabet, sul, num_steps=Settings.num_steps,
                                           reset_prob=Settings.reset_prob)

    # run the learning algorithm
    learned_model = run_Lstar(Util.input_alphabet, sul, eq_oracle, automaton_type='mealy', cache_and_non_det_check=True,
                              print_level=2)

    # close chrome
    sul.cleanup()

    # save and visualize learned model
    learned_model.save()
    learned_model.visualize(display_same_state_transitions=False)


if __name__ == "__main__":
    main()
