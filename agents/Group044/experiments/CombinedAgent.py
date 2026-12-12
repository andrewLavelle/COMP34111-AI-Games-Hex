from ..MonteCarloAgent import MonteCarloAgent
from .ProgressiveWideningAgent import ProgressiveWideningMCTS
from .OptimisedHeuristicExpansionAgent import OptimisedHeuristicExpansionMCTS


class CombinedMCTS(OptimisedHeuristicExpansionMCTS):

    def select(self, node):
        return ProgressiveWideningMCTS.select(self, node)


class CombinedAgent(MonteCarloAgent):

    def __init__(self, colour):
        super().__init__(colour)

        self.mcts = CombinedMCTS(
            self.iterations,
            self.exp_constant
        )