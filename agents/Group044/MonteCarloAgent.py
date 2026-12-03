from src.AgentBase import AgentBase
from src.Board import Board
from src.Colour import Colour
from src.Move import Move

from Group044.MCTS import MCTS
from random import choice
import math

SEARCH_BUDGET = 1000
EXPLORATION_CONSTANT = math.sqrt(2)

class MonteCarloAgent(AgentBase):
    def __init__(self, colour: Colour) -> None:
        super().__init__(colour)
        self.iterations = SEARCH_BUDGET
        self.exp_constant = EXPLORATION_CONSTANT
        self.mcts = MCTS()
        
    def make_move(self, turn: int, board: Board, opp_move: Move | None) -> Move:
        return super().make_move(turn, board, opp_move)