from scipy.optimize import brentq
from node import Node
from edge import Edge
import numpy as np

class Household:

    def __init__(self,
                 household_id,
                 avg_household_weight,
                 avg_household_size,
                 rng,
                 avg_node_connections
                 ):

        # parameters
        self.household_id = household_id
        self.avg_household_weight = avg_household_weight
        self.avg_household_size = avg_household_size
        self.rng = rng
        self.avg_node_connections = avg_node_connections

        self.members = []
        self.edges = []

        self.construct_household()


    # compute expected value of the Zero truncated Poisson distribution.
    def truncated_mean(self, lam):
        return lam / (1 - np.exp(-lam))


    # obtain the lambda for a zero truncated poisson distribution
    # based on provided average household size.
    def get_zero_truncated_lam(self):
        target_mean = self.avg_household_size
        lam = brentq(
            lambda x: self.truncated_mean(x) - target_mean,
            0.001, # to ensure lambda is not 0
            target_mean # lambda of zero truncated is always smaller
        )
        return lam


    # create a household with fully interconnected nodes.
    # return edges within household.
    def construct_household(self):

        # use zero-truncated poisson distribution to avoid 
        # households of size 0.
        lam = self.get_zero_truncated_lam()
        num_household_members = 0
        while num_household_members == 0:
            num_household_members = self.rng.poisson(lam=lam)

        # create node for each household member,
        # and edge to each existing household member.
        for n in range(num_household_members):
            # create node
            node = Node(num_household_members - 1, (self.household_id, n), self.rng, self.avg_node_connections)
            self.members.append(node)

            # add edges to existing members.
            for m in range(len(self.members)-1):
                edge = Edge(node, self.members[m], self.rng, self.avg_household_weight)
                self.edges.append(edge)

    # return edges of household.
    def get_edges(self):
        return self.edges