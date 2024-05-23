import logging
from EqOracleType import EqOracleType

# URL to starting point of learning algorithm
# recommended to use main website URL because it typically defaults to home page
initial_url = "https://ki-re-ru.github.io/CarAlarmSystem_Demo/"

# collection of URLs used to generate the input alphabet
# if webpages outside the scope are reached exploration will not continue from there
urls_in_scope = ["https://ki-re-ru.github.io/CarAlarmSystem_Demo/index.html",
                 "https://ki-re-ru.github.io/CarAlarmSystem_Demo/armed.html",
                 "https://ki-re-ru.github.io/CarAlarmSystem_Demo/alarm.html"]

# logging level determines output to console
logging_level = logging.WARNING  # DEBUG < INFO < WARNING < ERROR < CRITICAL

# equivalence oracle to use during L* algorithm
equivalence_oracle = EqOracleType.STATE_PREFIX

# settings for StatePrefixEqOracle
walks_per_state = 50   # UINT
walk_len = 20          # UINT
depth_first = True     # BOOL

# settings for RandomWalkEqOracle
num_steps = 100000     # UINT
reset_prob = 0.12      # FLOAT 0.0 - 1.0
