from src.AgentBase import AgentBase
from src.Board import Board
from src.Colour import Colour
from src.Move import Move

from .MCTS import MCTS
from .Heuristics import should_swap_opening
from random import choice
import math

SEARCH_BUDGET = 1000
EXPLORATION_CONSTANT = math.sqrt(2)

class MonteCarloAgent(AgentBase):
    def __init__(self, colour: Colour) -> None:
        super().__init__(colour)
        self.iterations = SEARCH_BUDGET
        self.exp_constant = EXPLORATION_CONSTANT
        self.mcts = MCTS(self.iterations, self.exp_constant)
        
    def make_move(self, turn: int, board: Board, opp_move: Move | None) -> Move:
        # Decide on swapping
        if turn == 2 and opp_move is not None and self.should_swap(opp_move, board.size):
            return Move(-1, -1)
        # Perform main mcts search
        return self.mcts.search(board, self.colour)
    
    @staticmethod
    def should_swap(move: Move, size: int) -> bool:
        return should_swap_opening(move, size)