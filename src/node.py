from disease_states import DiseaseState

class Node:

    def __init__(self, num_connections, id, rng, avg_node_connections, edges):

        # for disease spread simulation.
        self.state = DiseaseState.SUSCEPTIBLE
        self.prev_state = DiseaseState.SUSCEPTIBLE
        self.staying_home = 0 # 0 if not isolating, 1 if isolating.
        self.time_of_next_change = -1

        # for network building.
        self.avg_node_connections = avg_node_connections
        self.rng = rng
        self.num_connections = num_connections 
        self.id = id
        self.target_connections = round(self.rng.poisson(lam = self.avg_node_connections)) - num_connections
        self.edges = edges


    # change node from state S to state E.
    def set_S_to_E(self, shape, scale):
        self.prev_state = self.state
        self.state = DiseaseState.EXPOSED

        # get duration of E in days.
        duration = self.rng.gamma(
        shape = shape,
        scale = scale,
        )

        # generate day of next change.
        self.time_of_next_change = self.sim_time + round(duration)



    # change node from state E to state P.
    def set_E_to_P(self, shape, scale):
        self.prev_state = self.state
        self.state = DiseaseState.PRESYMPTOMATIC
    
        # get duration of P in days.
        duration = self.rng.gamma(
        shape = shape,
        scale = scale,
        )
    
        # generate day of next change.
        self.time_of_next_change = self.sim_time + round(duration)


    # change node from state E to state P.
    def set_P_to_I(self, shape, scale):
        self.prev_state = self.state
        self.state = DiseaseState.INFECTIOUS
        
        # get duration of P in days.
        duration = self.rng.gamma(
        shape = shape,
        scale = scale,
        )
        
        # generate day of next change.
        self.time_of_next_change = self.sim_time + round(duration)


    # change node from state I to state R.
    def set_I_to_R(self):
        self.prev_state = self.state
        self.state = DiseaseState.RECOVERED
            
        # generate day of next change.
        self.time_of_next_change = -1
    
