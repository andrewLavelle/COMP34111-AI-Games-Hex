from src.Board import Board
from src.Colour import Colour
from src.Move import Move

from agents.Group044.Heuristics import shortest_path
from agents.Group044.MCTSNode import MCTSNode, opposite
from agents.Group044.MonteCarloAgent import MonteCarloAgent
from agents.Group044.experiments.HeuristicExpansionAgent import HeuristicExpansionMCTS

import random
from copy import deepcopy


def evaluate_move_optimised(
    board: Board, move: Move, colour: Colour
) -> int:

    original_colour = board.tiles[move.x][move.y].colour

    board.set_tile_colour(move.x, move.y, colour)

    try:
        own_distance = shortest_path(board, colour)
        opp_distance = shortest_path(board, opposite(colour))

        return opp_distance - own_distance

    finally:
        board.set_tile_colour(
            move.x, move.y, original_colour
        )


class OptimisedHeuristicExpansionMCTS(HeuristicExpansionMCTS):

    def expand(self, node: MCTSNode) -> MCTSNode:

        candidates = random.sample(
            node.untried_moves,
            min(5, len(node.untried_moves))
        )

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


class OptimisedHeuristicExpansionAgent(MonteCarloAgent):

    def __init__(self, colour):
        super().__init__(colour)

        self.mcts = OptimisedHeuristicExpansionMCTS(
            self.iterations,
            self.exp_constant
        )