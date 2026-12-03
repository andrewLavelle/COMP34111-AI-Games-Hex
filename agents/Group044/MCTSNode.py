from src.AgentBase import AgentBase
from src.Board import Board
from src.Colour import Colour
from src.Move import Move

class MCTSNode():
    def __init__(self, board: Board, player_to_move: Colour, parent: MCTSNode | None, move: Move | None, player_just_moved: Colour | None) -> None:
        self.board = board
        self.parent = parent
        self.children = []
        self.move = move
        self.player_to_move = player_to_move
        self.player_just_moved = player_just_moved
        self.visits = 0
        self.wins = 0
        self.untried_moves = []
    
    def is_terminal(self) -> bool:
        pass
    
    def is_fully_expanded(self) -> bool:
        pass
    
    def uct_score(self, exp_constant: float) -> float:
        pass
    
    def best_child(self, exp_constant: float) -> MCTSNode:
        pass
    
    def update(self, winner: Colour) -> None:
        pass
    
    def get_legal_moves() -> list[Move]:
        pass