import math

from agents.Group044.MonteCarloAgent import MonteCarloAgent
from src.Colour import Colour

class _ExplorationAgent(MonteCarloAgent):
    CONSTANT = math.sqrt(2)
    
    def __init__(self, colour: Colour) -> None:
        super().__init__(colour, exp_constant=self.CONSTANT)

class Exploration0Agent(_ExplorationAgent):
    CONSTANT = 0
        
class Exploration025Agent(_ExplorationAgent):
    CONSTANT = 0.25
    
class Exploration05Agent(_ExplorationAgent):
    CONSTANT = 0.5
        
class Exploration1Agent(_ExplorationAgent):
    CONSTANT = 1
        
class Exploration2Agent(_ExplorationAgent):
    CONSTANT = 2
        
class Exploration4Agent(_ExplorationAgent):
    CONSTANT = 4