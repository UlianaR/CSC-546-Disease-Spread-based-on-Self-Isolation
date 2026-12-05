import numpy as np

class Network:

    
    def __init__(
            self,
            num_households,
            avg_household_size,
            avg_household_weight,
            avg_node_connections,
            avg_community_weight,
            seed
    ):
        # parameters
        self.num_households = num_households
        self.avg_household_size = avg_household_size
        self.avg_household_weight = avg_household_weight
        self.avg_community_weight = avg_community_weight
        self.rng = np.random.default_rng(seed)

        # network structure.
        self.nodes = {}
        self.edges = []
        self.households = {}

        self.construct_network()



    # constructs network for given parameters by constructing households
    # and then adding community connections.
    def construct_network(self):

        for h in range(self.num_households):

            # construct a household.
            household = Household(h, self.avg_household_weight, self.avg_household_size, self.rng)

            # add cross-household connections for current household.
            self.add_community_connections(household)



    # add connections to members outside the household.
    def add_community_connections(self, household):
        # add community connections based on average number of total
        # connections in a day per person.
        for m in household.members:
            num_connections = self.rng.poisson(lam = self.avg_node_connections)

            






            
        

        