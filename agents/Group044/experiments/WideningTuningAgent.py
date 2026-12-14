from agents.Group044.MonteCarloAgent import MonteCarloAgent
from agents.Group044.MCTSNode import MCTSNode
from agents.Group044.experiments.CandidateSizeAgent import CandidateSizeMCTS
from agents.Group044.experiments.EqualTimeAgent import MOVE_TIME, MAX_ITERATIONS


class WideningTuningMCTS(CandidateSizeMCTS):

    def __init__(self, iterations, exp_constant,
                 k=2.0, alpha=0.5, time_limit=None):

        super().__init__(
            iterations,
            exp_constant,
            candidate_size=3,
            time_limit=time_limit
        )

        self.k = k
        self.alpha = alpha

    def select(self, node: MCTSNode) -> MCTSNode:

        while not node.is_terminal():

            max_children = max(
                1,
                int(self.k * node.visits ** self.alpha)
            )

            if (
                not node.is_fully_expanded()
                and len(node.children) < max_children
            ):
                return node

            node = node.best_child(self.exp_constant)

        return node


class WideningTuningAgent(MonteCarloAgent):

    K = 2.0
    ALPHA = 0.5

    def __init__(self, colour):
        super().__init__(colour)

        self.mcts = WideningTuningMCTS(
            MAX_ITERATIONS,
            self.exp_constant,
            k=self.K,
            alpha=self.ALPHA,
            time_limit=MOVE_TIME
        )


class K1Agent(WideningTuningAgent):
    K = 1.0


class K2Agent(WideningTuningAgent):
    K = 2.0


class K3Agent(WideningTuningAgent):
    K = 3.0


class K4Agent(WideningTuningAgent):
    K = 4.0

class Alpha03Agent(WideningTuningAgent):
    K = 1.0
    ALPHA = 0.3


class Alpha05Agent(WideningTuningAgent):
    K = 1.0
    ALPHA = 0.5


class Alpha07Agent(WideningTuningAgent):
    K = 1.0
    ALPHA = 0.7