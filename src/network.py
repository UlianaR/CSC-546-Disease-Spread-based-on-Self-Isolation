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

        fig, ax = plt.subplots(figsize=(9, 7))

        # Compact positions for the household centres.
        household_centres = [
            (0, 0),
            (3.5, 0),
            (1.75, 3.0)
        ]

        household_positions = {}

        for i, household_id in enumerate(self.households):
            household_positions[household_id] = household_centres[i % 3]

        # Position individual members close to their household centre.
        node_positions = {}

        for household_id, household in self.households.items():

            center_x, center_y = household_positions[household_id]
            num_members = len(household.members)

            for i, node in enumerate(household.members):

                angle = 2 * np.pi * i / num_members

                x = center_x + 0.35 * np.cos(angle)
                y = center_y + 0.35 * np.sin(angle)

                node_positions[node] = (x, y)

        # Draw community edges first so household edges and nodes
        # remain visually prominent.
        for edge in self.edges:

            if edge.node1.id[0] != edge.node2.id[0]:

                x1, y1 = node_positions[edge.node1]
                x2, y2 = node_positions[edge.node2]

                ax.annotate(
                    "",
                    xy=(x2, y2),
                    xytext=(x1, y1),
                    arrowprops=dict(
                        arrowstyle="-",
                        color="#555555",
                        linewidth=1.2,
                        alpha=0.45,
                        connectionstyle="arc3,rad=0.12"
                    )
                )

        # Draw household edges.
        for edge in self.edges:

            if edge.node1.id[0] == edge.node2.id[0]:

                x1, y1 = node_positions[edge.node1]
                x2, y2 = node_positions[edge.node2]

                ax.plot(
                    [x1, x2], [y1, y2],
                    color="#2878B5",
                    linewidth=2,
                    alpha=0.85,
                    zorder=2
                )

        # Draw nodes.
        for household_id, household in self.households.items():

            x = [node_positions[n][0] for n in household.members]
            y = [node_positions[n][1] for n in household.members]

            ax.scatter(
                x, y,
                s=130,
                label=f"Household {household_id}",
                edgecolors="black",
                linewidths=0.8,
                zorder=3
            )

        ax.set_title("Population Contact Network", fontsize=15)
        ax.legend(title="Households", loc="upper right")
        ax.axis("off")
        ax.margins(0.15)

        plt.savefig(
            "network_visualization.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()





            
        

        