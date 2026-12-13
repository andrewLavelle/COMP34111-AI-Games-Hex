from src.AgentBase import AgentBase
from src.Board import Board
from src.Colour import Colour
from src.Move import Move

from .MCTS import MCTS
from random import choice
import math

SEARCH_BUDGET = 1000
EXPLORATION_CONSTANT = math.sqrt(2)

class MonteCarloAgent(AgentBase):
    def __init__(self, colour: Colour, iterations: int=SEARCH_BUDGET, exp_constant: float=EXPLORATION_CONSTANT) -> None:
        super().__init__(colour)
        self.iterations = iterations
        self.exp_constant = exp_constant
        self.mcts = MCTS(self.iterations, self.exp_constant)
        
    def make_move(self, turn: int, board: Board, opp_move: Move | None) -> Move:
        # Decide on swapping
        if turn == 2 and opp_move is not None and self.should_swap(opp_move, board.size):
            return Move(-1, -1)
        # Perform main mcts search
        return self.mcts.search(board, self.colour)
    
    @staticmethod
    def should_swap(move: Move, size: int) -> bool:
        # Check if the opponent played within an inner region of the board
        # If so, swap, as central positions can be better
        margin = 2
        in_margin = margin <= move.x < size-margin and margin <= move.y < size - margin
        return in_margin