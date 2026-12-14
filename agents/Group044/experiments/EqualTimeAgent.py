from agents.Group044.MCTS import MCTS
from agents.Group044.MonteCarloAgent import MonteCarloAgent

from agents.Group044.experiments.ProgressiveWideningAgent import ProgressiveWideningMCTS
from agents.Group044.experiments.OptimisedHeuristicExpansionAgent import OptimisedHeuristicExpansionMCTS
from agents.Group044.experiments.CombinedAgent import CombinedMCTS


MOVE_TIME = 2.0
MAX_ITERATIONS = 10**9


class EqualTimeBaselineAgent(MonteCarloAgent):

    def __init__(self, colour):
        super().__init__(colour)

        self.mcts = MCTS(
            MAX_ITERATIONS,
            self.exp_constant,
            time_limit=MOVE_TIME
        )


class EqualTimePWAgent(MonteCarloAgent):

    def __init__(self, colour):
        super().__init__(colour)

        self.mcts = ProgressiveWideningMCTS(
            MAX_ITERATIONS,
            self.exp_constant,
            time_limit=MOVE_TIME
        )


class EqualTimeHeuristicAgent(MonteCarloAgent):

    def __init__(self, colour):
        super().__init__(colour)

        self.mcts = OptimisedHeuristicExpansionMCTS(
            MAX_ITERATIONS,
            self.exp_constant,
            time_limit=MOVE_TIME
        )


class EqualTimeCombinedAgent(MonteCarloAgent):

    def __init__(self, colour):
        super().__init__(colour)

        self.mcts = CombinedMCTS(
            MAX_ITERATIONS,
            self.exp_constant,
            time_limit=MOVE_TIME
        )