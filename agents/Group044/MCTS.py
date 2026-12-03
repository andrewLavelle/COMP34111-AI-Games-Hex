import random
import time
from copy import deepcopy

from src.AgentBase import AgentBase
from src.Board import Board
from src.Colour import Colour
from src.Move import Move
from .MCTSNode import MCTSNode, opposite
from .Heuristics import evaluate_move

class MCTS():
    def __init__(self, iterations: int, exp_constant: float, time_limit: float | None = None) -> None:
        self.iterations = iterations
        self.exp_constant = exp_constant
        self.time_limit = time_limit
        self.root: MCTSNode | None = None
        
    def search(self, board: Board, colour: Colour) -> Move:
        # Root is the opposite colour, plr who just moved is the opposite
        self.root = MCTSNode(deepcopy(board), colour, None, None, opposite(colour))
        start = time.time()
        
        for _ in range(self.iterations):
            # Check for time limit breach, stop if so
            if self.time_limit and time.time() - start > self.time_limit:
                break
            
            # 4 stages of MCTS
            node = self.select(self.root)
            if not node.is_terminal():
                node = self.expand(node)
            winner = self.simulate(node)
            self.backprop(node, winner)
        
        return self.best_move(self.root)

    """
    def select(self, node: MCTSNode) -> MCTSNode:
        while not node.is_terminal() and node.is_fully_expanded():
            node = node.best_child(self.exp_constant)
        return node
    """

    def select(self, node: MCTSNode) -> MCTSNode:
        while not node.is_terminal():
            # Progressive widening allows deeper search before full expansion
            if node.can_expand():
                return node
            # If expansion is restricted, select an existing child using UCT
            node = node.best_child(self.exp_constant)
        return node

    """
    def expand(self, node: MCTSNode) -> MCTSNode:
        # Generate and perform random move
        move = node.untried_moves.pop(random.randrange(len(node.untried_moves)))
        new_board = deepcopy(node.board)
        new_board.set_tile_colour(move.x, move.y, node.player_to_move)
        
        # Expand tree to create child node and append it to node's children
        child = MCTSNode(new_board, opposite(node.player_to_move), node, move, node.player_to_move)
        node.children.append(child)
        
        return child
    """

    def expand(self, node: MCTSNode) -> MCTSNode:
        # Sample a small subset of untried moves to reduce evaluation cost
        candidates = random.sample(node.untried_moves, min(5, len(node.untried_moves)))

        # Prioritise moves with better shortest-path evaluations.
        move = max(candidates, key=lambda m: evaluate_move(node.board, m, node.player_to_move))

        node.untried_moves.remove(move)
        new_board = deepcopy(node.board)
        new_board.set_tile_colour(move.x, move.y, node.player_to_move)

        child = MCTSNode(new_board, opposite(node.player_to_move), node, move, node.player_to_move)
        node.children.append(child)

        return child
        
    def simulate(self, node: MCTSNode) -> Colour:
        board = deepcopy(node.board)
        if not node.is_terminal():
            # Alternate in filling random cells until a terminal position is reached.
            empty = [(x, y) for x in range(board.size) for y in range (board.size) if board.tiles[x][y].colour is None]
            random.shuffle(empty)
            colour = node.player_to_move
            
            for x, y in empty:
                board.set_tile_colour(x, y, colour)
                colour = opposite(colour)
        
        return Colour.RED if board.has_ended(Colour.RED) else Colour.BLUE
    
    def backprop(self, node: MCTSNode, winner: Colour) -> None:
        while node is not None:
            node.update(winner)
            node = node.parent
    
    def best_move(self, root: MCTSNode) -> Move:
        return max(root.children, key=lambda c: c.visits).move