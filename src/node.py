from disease_states import DiseaseState

class Node:

    def __init__(self, num_connections, id, rng, avg_node_connections):

        # for disease spread simulation.
        self.state = DiseaseState.SUSCEPTIBLE
        prev_state = DiseaseState.SUSCEPTIBLE
        self.isolating = 0 # 0 if not isolating, 1 if isolating.

        self.time_of_next_change = []
        self.time_of_next_change[0] = 0 # always 0
        self.time_of_next_change[1] = float('inf') # time of change from E to P
        self.time_of_next_change[2] = float('inf') # time of change from P to I
        self.time_of_next_change[3] = float('inf') # time of change from I to R


        # for network building.
        self.avg_node_connections = avg_node_connections
        self.rng = rng
        self.num_connections = num_connections 
        self.id = id
        self.target_connections = round(self.rng.poisson(lam = self.avg_node_connections)) - num_connections
