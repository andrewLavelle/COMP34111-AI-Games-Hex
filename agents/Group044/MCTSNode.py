from __future__ import annotations

from src.AgentBase import AgentBase
from src.Board import Board
from src.Colour import Colour
from src.Move import Move
import math

def opposite(colour: Colour) -> Colour:
    return Colour.RED if colour == Colour.BLUE else Colour.BLUE

class MCTSNode():
    def __init__(self, board: Board, player_to_move: Colour, parent: MCTSNode | None, move: Move | None, player_just_moved: Colour | None) -> None:
        self.board = board
        self.parent = parent
        self.children: list[MCTSNode] = []
        self.move = move
        self.player_to_move = player_to_move
        self.player_just_moved = player_just_moved
        self.visits = 0
        self.wins = 0 # wins from player_just_moved POV
        self._terminal = (player_just_moved is not None and board.has_ended(player_just_moved))
        self.untried_moves: list[Move] = [] if self._terminal else self.get_legal_moves()
    
    def is_terminal(self) -> bool:
        return self._terminal
    
    def is_fully_expanded(self) -> bool:
        return len(self.untried_moves) == 0
    
    def uct_score(self, exp_constant: float) -> float:
        # Unvisited nodes have high importance
        if self.visits == 0:
            return float("inf")
        # UCT formula
        exploitation = self.wins / self.visits
        exploration = exp_constant * math.sqrt(math.log(self.parent.visits) / self.visits)
        return exploitation + exploration
    
    def best_child(self, exp_constant: float) -> MCTSNode:
        return max(self.children, key=lambda c: c.uct_score(exp_constant))
    
    def update(self, winner: Colour) -> None:
        self.visits += 1
        if winner == self.player_just_moved:
            self.wins += 1
    
    def get_legal_moves(self) -> list[Move]:
        size = self.board.size
        return [Move(x, y)
                for x in range(size)
                for y in range(size)
                if self.board.tiles[x][y].colour is None]

    def can_expand(self, k: float = 2.0, alpha: float = 0.5) -> bool:
        # Gradually increase the number of allowed children as visits increase
        max_children = max(1, int(k * self.visits ** alpha))

        # Expand only if untried moves remain and the child limit is not reached
        return (not self.is_fully_expanded() and len(self.children) < max_children)