import random
from copy import deepcopy

from agents.Group044.MCTS import MCTS
from agents.Group044.MCTSNode import MCTSNode, opposite
from agents.Group044.MonteCarloAgent import MonteCarloAgent
#from agents.Group044.Heuristics import evaluate_move --> This line was commented as evlauate_move was removed
from agents.Group044.Heuristics import evaluate_move_optimised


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
            key=lambda m: evaluate_move_optimised(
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