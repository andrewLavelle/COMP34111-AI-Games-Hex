import random
from copy import deepcopy

from agents.Group044.MCTSNode import MCTSNode, opposite
from agents.Group044.MonteCarloAgent import MonteCarloAgent
from agents.Group044.experiments.CombinedAgent import CombinedMCTS
from agents.Group044.experiments.OptimisedHeuristicExpansionAgent import evaluate_move_optimised
from agents.Group044.experiments.EqualTimeAgent import MOVE_TIME, MAX_ITERATIONS


class CandidateSizeMCTS(CombinedMCTS):

    def __init__(self, iterations, exp_constant,
                 candidate_size, time_limit=None):
        super().__init__(iterations, exp_constant, time_limit)
        self.candidate_size = candidate_size

    def expand(self, node: MCTSNode) -> MCTSNode:
        candidates = random.sample(
            node.untried_moves,
            min(self.candidate_size, len(node.untried_moves))
        )

        move = max(
            candidates,
            key=lambda m: evaluate_move_optimised(
                node.board, m, node.player_to_move
            )
        )

        node.untried_moves.remove(move)

        new_board = deepcopy(node.board)
        new_board.set_tile_colour(
            move.x, move.y, node.player_to_move
        )

        child = MCTSNode(
            new_board,
            opposite(node.player_to_move),
            node,
            move,
            node.player_to_move
        )

        node.children.append(child)
        return child


class CandidateSizeAgent(MonteCarloAgent):

    CANDIDATE_SIZE = 5

    def __init__(self, colour):
        super().__init__(colour)

        self.mcts = CandidateSizeMCTS(
            MAX_ITERATIONS,
            self.exp_constant,
            candidate_size=self.CANDIDATE_SIZE,
            time_limit=MOVE_TIME
        )


class Candidate2Agent(CandidateSizeAgent):
    CANDIDATE_SIZE = 2


class Candidate3Agent(CandidateSizeAgent):
    CANDIDATE_SIZE = 3


class Candidate5Agent(CandidateSizeAgent):
    CANDIDATE_SIZE = 5


class Candidate10Agent(CandidateSizeAgent):
    CANDIDATE_SIZE = 10