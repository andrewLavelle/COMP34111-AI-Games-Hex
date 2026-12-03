from src.AgentBase import AgentBase
from src.Board import Board
from src.Colour import Colour
from src.Move import Move
from Group044.MCTSNode import MCTSNode 

class MCTS():
    def __init__(self, iterations: int, exp_constant: float) -> None:
        self.iterations = iterations
        self.exp_constant = exp_constant
        self.root = MCTSNode(None)
        
    def search(self, board: Board, colour: Colour) -> Move:
        pass
    
    def select(node: MCTSNode) -> MCTSNode:
        pass
    
    def expand(node: MCTSNode) -> MCTSNode:
        pass
    
    def simulate(node: MCTSNode) -> Colour:
        pass
    
    def backprop(node: MCTSNode, winner: Colour) -> None:
        pass
    
    def best_move(root: MCTSNode) -> Move:
        pass