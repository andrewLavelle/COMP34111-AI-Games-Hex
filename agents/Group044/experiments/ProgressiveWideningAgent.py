from agents.Group044.MCTS import MCTS
from agents.Group044.MCTSNode import MCTSNode
from agents.Group044.MonteCarloAgent import MonteCarloAgent


class ProgressiveWideningMCTS(MCTS):
    def select(self, node: MCTSNode) -> MCTSNode:
        while not node.is_terminal():

            # Limit expansion based on the node's visit count.
            max_children = max(1, int(2.0 * node.visits ** 0.5))

            if (not node.is_fully_expanded() and len(node.children) < max_children):
                return node

            node = node.best_child(self.exp_constant)

        return node


class ProgressiveWideningAgent(MonteCarloAgent):
    def __init__(self, colour):
        super().__init__(colour)

        self.mcts = ProgressiveWideningMCTS(
            self.iterations,
            self.exp_constant
        )