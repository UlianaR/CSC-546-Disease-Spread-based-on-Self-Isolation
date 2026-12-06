
class Edge:

    def __init__(self, node1, node2, rng, avg_weight):
        self.node1 = node1
        self.node2 = node2
        self.rng = rng
        self.weight = self.rng.poisson(avg_weight)
        self.default_weight = self.weight #when weight gets temporarily modified.
