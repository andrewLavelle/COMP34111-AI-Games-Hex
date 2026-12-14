from agents.Group044.MonteCarloAgent import MonteCarloAgent
from agents.Group044.experiments.ProgressiveWideningAgent import ProgressiveWideningMCTS
from agents.Group044.experiments.OptimisedHeuristicExpansionAgent import OptimisedHeuristicExpansionMCTS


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