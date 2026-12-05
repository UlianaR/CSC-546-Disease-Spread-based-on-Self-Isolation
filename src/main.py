from network import Network

# Network parameters
NUM_HOUSEHOLDS = 1000 #set as large as our computer can handle
AVG_HOUSEHOLD_SIZE = 2.4
AVG_CONNECTIONS = 12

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

# Experiment parameters
# NUM_RUNS = 10
NETWORK_SEED = 42
SIMULATION_SEED = 546
# MAX_SIMULATION_DAYS = 365



def main():

    # create first network.
    network1 = Network(NUM_HOUSEHOLDS,
                       AVG_HOUSEHOLD_SIZE,
                       AVG_HOUSEHOLD_WEIGHT,
                       AVG_CONNECTIONS,
                       AVG_COMMUNITY_WEIGHT,
                       NETWORK_SEED)
    #network1.visualize()

    # start disease spread sim. with defined probability of staying home.
    probability_to_stay_home = 0.5
    disease_spread = DiseaseSpread(network1,
                                probability_to_stay_home,
                                SIMULATION_SEED,
                                MEAN_LATENT_PERIOD,
                                MEAN_PRESYMPTOMATIC_PERIOD,
                                MEAN_INFECTIOUS_PERIOD,
                                STANDARD_DEVIATION,
                                BASE_TRANSMISSION_PROBABILITY)

    print("disease spread sim. complete! ") #test


if __name__ == "__main__":
    main()