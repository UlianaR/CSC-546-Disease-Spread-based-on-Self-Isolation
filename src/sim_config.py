from network import Network
from disease_spread import DiseaseSpread

# Network parameters
NUM_HOUSEHOLDS = 1000 # default: 1000
AVG_HOUSEHOLD_SIZE = 2.4 # default: 2.4
AVG_CONNECTIONS = 12 # default: 12
NETWORK_SEED = 42

# Contact parameters
# Weights based on statistic that people who work in-person spend ~30% of their time
# outside of their home.
AVG_HOUSEHOLD_WEIGHT = 16.8
AVG_COMMUNITY_WEIGHT = 7.2
BASE_TRANSMISSION_PROBABILITY = 0.0366 # per hour

# Disease parameters
MEAN_LATENT_PERIOD = 0.9 # for Exposed state
MEAN_PRESYMPTOMATIC_PERIOD = 0.7 # for Presymtomatic state
MEAN_INFECTIOUS_PERIOD = 2 # for Infectious state
STANDARD_DEVIATION = 0.5


# run a single simulation with current configurations - for testing
def test_simulation():

    # fixed network across all experiments.
    network = Network(NUM_HOUSEHOLDS,
                       AVG_HOUSEHOLD_SIZE,
                       AVG_HOUSEHOLD_WEIGHT,
                       AVG_CONNECTIONS,
                       AVG_COMMUNITY_WEIGHT,
                       NETWORK_SEED)
    #network.visualize() #for smaller number of households

    
    # EXPERIMENT - test 5 different probabilities, 10(?) different seeds each (???).

    # the probability of staying home (not going to work) for the experiment.
    # 0%
    probability_to_stay_home = 0.5
    # 25%
    # probability_to_stay_home = 0.25
    # # 50%
    # probability_to_stay_home = 0.5
    # # 75%
    # probability_to_stay_home = 0.75
    # # 100%
    # probability_to_stay_home = 1

    seed = 546
    # create new disease_spread for each probability and seed.
    disease_spread = DiseaseSpread(network,
                                probability_to_stay_home,
                                seed,
                                MEAN_LATENT_PERIOD,
                                MEAN_PRESYMPTOMATIC_PERIOD,
                                MEAN_INFECTIOUS_PERIOD,
                                STANDARD_DEVIATION,
                                BASE_TRANSMISSION_PROBABILITY)
    total_time = disease_spread.get_total_sim_time()

    print("Disease spread time: " + str(total_time))
