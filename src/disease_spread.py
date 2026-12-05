import numpy as np
from disease_states import DiseaseState

class DiseaseSpread:

    def __init__(self,
                network,
                prob_of_staying_home,
                simulation_seed,
                mean_latent_period,
                mean_presymptomatic_period,
                mean_infectious_period,
                std_dev):

        self.prob_of_staying_home = prob_of_staying_home
        self.network = network
        self.mean_latent_period = mean_latent_period
        self.mean_presymptomatic_period = mean_presymptomatic_period
        self.mean_infectious_period = mean_infectious_period
        self.std_dev = std_dev

        self.sim_time = 0
        self.rng = np.random.default_rng(simulation_seed)
        self.num_sick = 0 # keeps track of all nodes that are E, P, and I at current time.

        # compute parameters for gamma distributions of E, P, and I durations.
        self.e_shape, self.e_scale = self.get_gamma_parameters(mean_latent_period, std_dev)
        self.p_shape, self.p_scale = self.get_gamma_parameters(mean_presymptomatic_period, std_dev)
        self.i_shape, self.i_scale = self.get_gamma_parameters(mean_infectious_period, std_dev)

        self.introduce_disease()
        self.spread_disease()



    # compute parameters for gamma distribution.
    def get_gamma_parameters(self, mean, std_dev):
        shape = (mean / std_dev) ** 2
        scale = (std_dev ** 2) / mean
        return shape, scale


    # set initial state of simulation by choosing one node in the network
    # to be E while all others are in their default state S.
    def introduce_disease(self):
        sick_node = self.rng.choice(self.network.nodes)
        self.set_S_to_E(sick_node)



    # change node from state S to state E.
    def set_S_to_E(self, node):
        node.prev_state = node.state
        node.state = DiseaseState.EXPOSED

        # get duration of E in days.
        e_duration = self.rng.gamma(
        shape = self.e_shape,
        scale = self.e_scale,
        )

        # generate day of next change.
        node.time_of_next_change = self.sim_time + round(e_duration)

        self.num_sick += 1



    # update state of a node if needed.
    # returns 1 if edges need to be updated, 0 otherwise.
    def updateState(self, node):

        update_edges = 0
    
        # if state is SUSCEPTIBLE
        if (node.state == DiseaseState.SUSCEPTIBLE):
            prob_of_getting_sick = self.network.get_prob_of_getting_sick(node)
            caught_disease = int(self.rng.random() < prob_of_getting_sick)
            if caught_disease:
                node.set_S_to_E()
                self.num_sick += 1

        # if state is EXPOSED
        if (node.state == DiseaseState.EXPOSED):
            if (node.time_next_change == self.sim_time):
                node.set_E_to_P()

        # if state is PRESYMPTOMATIC
        if (node.state == DiseaseState.PRESYMPTOMATIC):
            if (node.time_next_change == self.sim_time):
                node.set_P_to_I()

                # determine if person stays home.
                stays_home = int(self.rng.random() < self.prob_of_staying_home)
                if (stays_home):
                    node.staying_home = 1
                    update_edges = 1

        # if state is INFECTIOUS
        if (node.state == DiseaseState.INFECTIOUS):
            if (node.time_next_change == self.sim_time):
                if (node.staying_home == 1):
                    update_edges = 1
                node.set_I_to_R()
                self.num_sick -= 1

        # do nothing if state is RECOVERED

        # ensure that prev. node is updated to the current one.
        if (node.prev_node != node.node):
            node.prev_node = node.node

        return update_edges

                



    # spread disease for each day.
    def spread_disease(self):

        # list of nodes sorted by household and node id.
        nodes = self.network.nodes

        # iterate until no one is sick.
        while (self.num_sick > 0):

            node_edges_to_update = []

            # update state of each node.
            for node in nodes:
                update_edges = self.updateState(node)

                # if edges need to be updated for this node, keep track of the node.
                if (update_edges == 1):
                    node_edges_to_update.append(node)


            # update all edges.
            self.update_edges(node_edges_to_update)

            # increase time.
            self.sim_time += 1



