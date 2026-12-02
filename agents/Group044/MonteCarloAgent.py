from src.AgentBase import AgentBase
from src.Board import Board
from src.Colour import Colour
from src.Move import Move

class MonteCarloAgent(AgentBase):
    def __init__(self, colour):
        super().__init__(colour)
        
    def make_move(self, turn, board, opp_move):
        return super().make_move(turn, board, opp_move)