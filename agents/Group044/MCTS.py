import random
import time
from copy import deepcopy

from src.AgentBase import AgentBase
from src.Board import Board
from src.Colour import Colour
from src.Move import Move
from agents.Group044.MCTSNode import MCTSNode, opposite
from agents.Group044.Heuristics import evaluate_move_optimised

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
    
    def select(self, node: MCTSNode) -> MCTSNode:
        while not node.is_terminal():

            # Limit expansion based on the node's visit count
            max_children = max(1, int(2.0*node.visits**0.5))

            if (not node.is_fully_expanded() and len(node.children) < max_children):
                return node

            node = node.best_child(self.exp_constant)

        return node
    
    def expand(self, node: MCTSNode) -> MCTSNode:

        candidates = random.sample(node.untried_moves,min(10, len(node.untried_moves)))

        move = max(candidates,key=lambda m: evaluate_move_optimised(node.board, m, node.player_to_move))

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
    
    def backprop(self, node: MCTSNode | None, winner: Colour) -> None:
        while node is not None:
            node.update(winner)
            node = node.parent
    
    def best_move(self, root: MCTSNode) -> Move:
        if not root.children:
            # Time limit immediately hit (rare but possible)
            # Just return any legal move instead of crashing
            return random.choice(root.untried_moves)
        
        best_move = max(root.children, key=lambda c: c.visits)
        assert best_move.move is not None
        return best_move.move