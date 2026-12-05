import numpy as np
from household import Household
from edge import Edge
import matplotlib.pyplot as plt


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
        self.avg_node_connections = avg_node_connections
        self.avg_community_weight = avg_community_weight
        self.rng = np.random.default_rng(seed)

        # network structure.
        self.nodes = []
        self.edges = []
        self.households = {}

        self.construct_network()




    # constructs network for given parameters by constructing households
    # and then adding community connections.
    def construct_network(self):

        for h in range(self.num_households):

            # construct a household.
            household = Household(h, 
                                  self.avg_household_weight,
                                  self.avg_household_size,
                                  self.rng,
                                  self.avg_node_connections)

            # save household, nodes, and edges.
            self.households[h] = household
            self.nodes = self.nodes + household.members
            self.edges = self.edges + household.get_edges()

        # for each node, add some cross-household connections.
        self.add_community_connections()
 


    # check if an edge between two nodes exists.
    def has_edge(self, node1, node2):
        for edge in self.edges:
            if ((edge.node1 == node1 and edge.node2 == node2) or
                (edge.node1 == node2 and edge.node2 == node1)):
                return True

        return False



    # add connections to members outside the household.
    def add_community_connections(self):

        # set list of nodes with remaining connections.
        nodes_left = [
            node for node in self.nodes
            if node.target_connections > 0
        ]

        # track number of consecutive iterations without progress to stop
        # trying to match nodes.
        iterations_without_progress = 0
        max_iterations_without_progress = 100

        # pick 2 nodes at random to form an edge.
        while (len(nodes_left) >= 2 and iterations_without_progress < max_iterations_without_progress):
            node1 = self.rng.choice(nodes_left)
            node2 = self.rng.choice(nodes_left)

            # check that both nodes are not the same and do not have a connecting edge.
            if (node1.id != node2.id and not self.has_edge(node1, node2)):
                # create new edge.
                edge = Edge(node1, node2, self.rng, self.avg_community_weight)
                self.edges.append(edge)
                iterations_without_progress = 0
                # remove nodes from remaining list they have no more connections left.
                node1.target_connections -= 1
                node2.target_connections -= 1
                if (node1.target_connections <= 0):
                    nodes_left.remove(node1)
                if (node2.target_connections <= 0):
                    nodes_left.remove(node2)
            else:
                # no progress made.
                iterations_without_progress += 1



    # visualize network.
    def visualize(self):

        fig, ax = plt.subplots(figsize=(12, 10))

        # Assign a position to each household.
        num_households = len(self.households)

        household_positions = {}

        for i, household_id in enumerate(self.households):

            angle = 2 * np.pi * i / num_households

            household_positions[household_id] = (
                10 * np.cos(angle),
                10 * np.sin(angle)
            )

        # Assign a position to each individual.
        node_positions = {}

        for household_id, household in self.households.items():

            center_x, center_y = household_positions[household_id]

            num_members = len(household.members)

            for i, node in enumerate(household.members):

                angle = 2 * np.pi * i / num_members

                x = center_x + 0.8 * np.cos(angle)
                y = center_y + 0.8 * np.sin(angle)

                node_positions[node] = (x, y)

        # Draw edges.
        for edge in self.edges:

            x1, y1 = node_positions[edge.node1]
            x2, y2 = node_positions[edge.node2]

            if edge.node1.id[0] == edge.node2.id[0]:
                # Household connection.
                ax.plot(
                    [x1, x2], [y1, y2],
                    color="blue",
                    linewidth=0.8,
                    alpha=0.5
                )

            else:
                # Community connection.
                ax.plot(
                    [x1, x2], [y1, y2],
                    color="orange",
                    linewidth=0.8,
                    alpha=0.4
                )

        # Draw nodes, using a different color for each household.
        for household_id, household in self.households.items():

            x = [node_positions[n][0] for n in household.members]
            y = [node_positions[n][1] for n in household.members]

            ax.scatter(
                x, y,
                s=50,
                label=f"Household {household_id}"
            )

        ax.set_title("Population Contact Network")
        ax.axis("off")

        plt.savefig("network_visualization.png", dpi=300, bbox_inches="tight")
        plt.close()




            
        

        