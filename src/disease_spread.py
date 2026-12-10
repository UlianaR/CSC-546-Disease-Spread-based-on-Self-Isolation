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
                std_dev,
                base_transmission_probability):

        self.prob_of_staying_home = prob_of_staying_home
        self.network = network
        self.mean_latent_period = mean_latent_period
        self.mean_presymptomatic_period = mean_presymptomatic_period
        self.mean_infectious_period = mean_infectious_period
        self.std_dev = std_dev
        self.base_transmission_probability = base_transmission_probability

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
        sick_node.set_S_to_E(self.e_shape, self.e_scale, self.sim_time)
        self.num_sick += 1

        # node is already E at sim. time 0, so encode its time of next change accordingly.
        sick_node.time_of_next_change = sick_node.time_of_next_change - 1

        # if time of change is less than 0 (node is not meant to update for time 1), change states right away.
        if (sick_node.time_of_next_change < 0):
            sick_node.set_E_to_P(self.p_shape, self.p_scale, self.sim_time)
            sick_node.time_of_next_change = sick_node.time_of_next_change - 1
        if (sick_node.time_of_next_change < 0):
            sick_node.set_P_to_I(self.i_shape, self.i_scale, self.sim_time)
            sick_node.time_of_next_change = sick_node.time_of_next_change - 1
        if (sick_node.time_of_next_change < 0):
            sick_node.set_I_to_R()
            self.num_sick -= 1




    # determine if current node is infectious
    # node iteration is done over a sorted node list.
    # if curr_node comes after check_node, then use check_node's previous status as it has already
    # been updated for the next day.
    # if curr_node comes before check_node, then use check_node's current status.
    def is_infectious(self, curr_node, check_node):

        state = DiseaseState.SUSCEPTIBLE

        # get current iteration values.
        curr_household_id = curr_node.id[0]
        curr_member_id = curr_node.id[1]

        # get id of node to check to determine if it has been updated or not.
        check_household_id = check_node.id[0]
        check_member_id = check_node.id[1]

        # if node has already been updated.
        if ((curr_household_id > check_household_id) 
            or (curr_household_id == check_household_id and curr_member_id > check_member_id)):
                # node has already been updated for the day, so use prev_status.
                state = check_node.prev_state
        else:
            # node has not been updated yet, use current status
            state = check_node.state


        # if status is contagious, return 1.
        if (state == DiseaseState.PRESYMPTOMATIC or state == DiseaseState.INFECTIOUS):
            return 1

        return 0



    # compute a node's probability of getting sick based on its edges.
    def get_prob_of_getting_sick(self, node):
        all_edges = self.network.edges

        # get all edges connected to the node that are P or I.
        edges = [
            edge for edge in all_edges
            if (((edge.node1 == node)
                 and (self.is_infectious(node, edge.node2)))
                or ((edge.node2 == node)
                 and (self.is_infectious(node, edge.node1))))
        ]   

        # compute the probability of the current not getting infected in a full day.
        # see report for a more detailed derivation of this computation.
        prob_of_no_infection_in_a_day = 1
        prob_of_no_infection_in_an_hour = 1 - self.base_transmission_probability
        for edge in edges:
            prob_of_no_infection_in_a_day = prob_of_no_infection_in_a_day * (prob_of_no_infection_in_an_hour**edge.weight)

        prob_infection_in_a_day = 1 - prob_of_no_infection_in_a_day

        return prob_infection_in_a_day

        



    # update state of a node if needed.
    # returns 1 if edges need to be updated, 0 otherwise.
    def updateState(self, node):

        update_edges = 0
        updated = 0

        # in case a node skips a few states, keep track of its actual prev. state here.
        prev = node.state
    
        # if state is SUSCEPTIBLE
        if (node.state == DiseaseState.SUSCEPTIBLE):
            prob_of_getting_sick = self.get_prob_of_getting_sick(node)
            caught_disease = int(self.rng.random() < prob_of_getting_sick)
            if caught_disease:
                updated = 1
                node.set_S_to_E(self.e_shape, self.e_scale, self.sim_time)
                self.num_sick += 1

        # if state is EXPOSED
        if (node.state == DiseaseState.EXPOSED):
            if (node.time_of_next_change == self.sim_time):
                updated = 1
                node.set_E_to_P(self.p_shape, self.p_scale, self.sim_time)

        # if state is PRESYMPTOMATIC
        if (node.state == DiseaseState.PRESYMPTOMATIC):
            if (node.time_of_next_change == self.sim_time):
                updated = 1
                node.set_P_to_I(self.i_shape, self.i_scale, self.sim_time)

                # determine if person stays home.
                stays_home = int(self.rng.random() < self.prob_of_staying_home)
                if (stays_home):
                    node.staying_home = 1
                    update_edges = 1

        # if state is INFECTIOUS
        if (node.state == DiseaseState.INFECTIOUS):
            if (node.time_of_next_change == self.sim_time):
                if (node.staying_home == 1):
                    node.staying_home = 0
                    update_edges = 1
                updated = 1
                node.set_I_to_R()
                self.num_sick -= 1

        # do nothing if state is RECOVERED

        # set prev. state based on if node was updated or not.
        if (updated == 0):
            node.prev_state = node.state
        elif(updated == 1):
            node.prev_state = prev

        return update_edges


                
    # modify edge weights for nodes of people that are staying home
    # or no longer staying home.
    def update_edges(self, nodes):

        all_edges = self.network.edges

        for node in nodes:
            # get all edges with that node.
            edges = [
                edge for edge in all_edges
                if (edge.node1 == node) or (edge.node2 == node)
            ]
            for edge in edges:
                if (edge.node1.id[0] != edge.node2.id[0]):
                    # nodes are not from the same household.
                    # if node status is I, set weights to cross-household edges to 0.
                    if (node.state == DiseaseState.INFECTIOUS):
                        edge.weight = 0
                    # if node status is R, set weights to cross-household edges back to their default.
                    elif (node.state == DiseaseState.RECOVERED):
                        edge.weight = edge.default_weight
               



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

        return self.sim_time




    def get_total_sim_time(self):
        return self.sim_time



