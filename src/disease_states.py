from enum import Enum

class DiseaseState(Enum):
    SUSCEPTIBLE = "S"
    EXPOSED = "E"
    PRESYMPTOMATIC = "P"
    INFECTIOUS = "I"
    RECOVERED = "R"