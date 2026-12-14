from agents.Group044.MonteCarloAgent import MonteCarloAgent
from src.Colour import Colour

class _BudgetAgent(MonteCarloAgent):
    BUDGET = 1000
    
    def __init__(self, colour: Colour) -> None:
        super().__init__(colour, iterations=self.BUDGET)
        
class Budget250Agent(_BudgetAgent):
    BUDGET = 250
        
class Budget500Agent(_BudgetAgent):
    BUDGET = 500
    
class Budget1000Agent(_BudgetAgent):
    BUDGET = 1000
        
class Budget2000Agent(_BudgetAgent):
    BUDGET = 2000
        
class Budget4000Agent(_BudgetAgent):
    BUDGET = 4000   