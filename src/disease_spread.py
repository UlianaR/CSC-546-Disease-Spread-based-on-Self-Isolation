import numpy as np
from disease_states import DiseaseState

class DiseaseSpread:

    def __init__(self, network, prob_of_staying_home, simulation_seed, ):

        self.prob_of_staying_home = prob_of_staying_home
        self.network = network

        self.sim_time = 0
        self.rng = np.random.default_rng(simulation_seed)
        self.introduce_disease()

        self.spread_disease()


    # set initial state of simulation by choosing one node in the network
    # to be E while all others are in their default state S.
    def introduce_disease(self):
        sick_node = self.rng.choice(self.network.nodes)
        self.set_S_to_E(sick_node)


    # change node from state S to state E.
    def set_S_to_E(node):
        node.state = DiseaseState.EXPOSED
        # STOPPED HERE
