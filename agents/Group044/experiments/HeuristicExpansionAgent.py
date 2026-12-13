import random
from copy import deepcopy

from ..MCTS import MCTS
from ..MCTSNode import MCTSNode, opposite
from ..MonteCarloAgent import MonteCarloAgent
from ..Heuristics import evaluate_move


class HeuristicExpansionMCTS(MCTS):

    def expand(self, node: MCTSNode) -> MCTSNode:
        # Sample a subset of legal moves.
        candidates = random.sample(
            node.untried_moves,
            min(5, len(node.untried_moves))
        )

        # Select the move with the best heuristic score.
        move = max(
            candidates,
            key=lambda m: evaluate_move(
                node.board, m, node.player_to_move
            )
        )

        node.untried_moves.remove(move)

        new_board = deepcopy(node.board)
        new_board.set_tile_colour(
            move.x, move.y, node.player_to_move
        )

        child = MCTSNode(
            new_board,
            opposite(node.player_to_move),
            node,
            move,
            node.player_to_move
        )

        node.children.append(child)

        return child


class HeuristicExpansionAgent(MonteCarloAgent):

    def __init__(self, colour):
        super().__init__(colour)

        self.mcts = HeuristicExpansionMCTS(
            self.iterations,
            self.exp_constant
        )