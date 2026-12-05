import numpy as np
from household import Household
from edge import Edge


# contains edges, nodes, and households.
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
        self.nodes = []
        self.edges = []
        self.households = {}




    # constructs network for given parameters by constructing households
    # and then adding community connections.
    def construct_network(self):

        for h in range(self.num_households):

            # construct a household.
            household = Household(h, self.avg_household_weight, self.avg_household_size, self.rng)

            # save household nodes and edges.
            self.nodes = self.nodes + household.members
            self.edges = self.edges + household.get_edges()

        # for each node, add some cross-household connections.
        for node in self.nodes:
            self.add_community_connections(node)


    # check if an edge between two nodes exists.
    def has_edge(self, node1, node2):
        for edge in self.edges:
            if ((edge.node1 == node1 and edge.node2 == node2) or
                (edge.node1 == node2 and edge.node2 == node1)):
                return True

        return False



    # add connections to members outside the household.
    def add_community_connections(self, node):
        num_connections = self.rng.poisson(lam = self.avg_node_connections)
        num_community_connections = num_connections - node.num_connections


        # randomly select nodes to connect to.
        if (num_community_connections > 0):
            for connection in range(num_community_connections):
                node2_selected = 0
                num_iterations = 0
                while (node2_selected != 1):
                    node2 = self.rng.choice(self.nodes)
                    if (self.has_edge(node, node2) == False):
                        # edge between current node and random node does not exist.
                        edge = Edge(node, node2, self.rng, self.avg_community_weight)
                        self.edges.append(edge)
                        node2_selected = 1
                    # throw error if too many iterations.
                    if (num_iterations >= len(self.nodes)):
                        raise ValueError("Insufficient nodes to fufill connection parameters.")






            
        

        