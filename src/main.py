from network import Network

# Network parameters
NUM_HOUSEHOLDS = 8 #min. 8, set as large as our computer can handle
AVG_HOUSEHOLD_SIZE = 2.4
AVG_CONNECTIONS = 12

# Contact parameters
# Weights based on statistic that people who work in-person spend ~30% of their time
# outside of their home.
AVG_HOUSEHOLD_WEIGHT = 16.8
AVG_COMMUNITY_WEIGHT = 7.2

# Disease parameters
# MEAN_LATENT_PERIOD = 2.0
# MEAN_PRESYMPTOMATIC_PERIOD = 1.0
# MEAN_INFECTIOUS_PERIOD = 4.0

# Experiment parameters
# NUM_RUNS = 10
SEED = 42
# MAX_SIMULATION_DAYS = 365



def main():

    # create first network.
    network1 = Network(NUM_HOUSEHOLDS,
                       AVG_HOUSEHOLD_SIZE,
                       AVG_HOUSEHOLD_WEIGHT,
                       AVG_CONNECTIONS,
                       AVG_COMMUNITY_WEIGHT,
                       SEED)


    network1.visualize()


if __name__ == "__main__":
    main()