from src.AgentBase import AgentBase
from src.Board import Board
from src.Colour import Colour
from src.Move import Move

from agents.Group044.MCTS import MCTS
from agents.Group044.SwapHeuristics import should_swap_opening, fair_opening_moves
from random import choice
import time

# Selection + search constants
# Changed this from 2000 since dynamic time limit allows for different search budget, may change later
SEARCH_BUDGET = 10000
EXPLORATION_CONSTANT = 0.25
# Time management constants
TOTAL_BUDGET = 240.0
SAFETY = 0.9


class MonteCarloAgent(AgentBase):
    def __init__(self, colour: Colour, iterations: int = SEARCH_BUDGET, exp_constant: float = EXPLORATION_CONSTANT) -> None:
        super().__init__(colour)
        self.iterations = iterations
        self.exp_constant = exp_constant
        self.mcts = MCTS(self.iterations, self.exp_constant)
        self.time_used = 0.0

    def make_move(self, turn: int, board: Board, opp_move: Move | None) -> Move:
        # logic from time management agent
        start = time.time()
        empty = sum(1 for row in board.tiles for t in row if t.colour is None)
        moves_left = max(8, 0.35 * empty)
        remaining = TOTAL_BUDGET * SAFETY - self.time_used
        self.mcts.time_limit = max(0.05, remaining / moves_left)

        # Choose first move if red
        if turn == 1 and self.colour == Colour.RED:
            openings = fair_opening_moves(board.size)
            return choice(openings)

        # Decide on swapping
        if turn == 2 and opp_move is not None and self.should_swap(opp_move, board.size):
            return Move(-1, -1)

        # Perform main mcts search and log time used from search
        move = self.mcts.search(board, self.colour, opp_move)
        self.time_used += time.time() - start
        return move

    @staticmethod
    def should_swap(move: Move, size: int) -> bool:
        # Determine whether the agent should swap
        return should_swap_opening(move, size)
