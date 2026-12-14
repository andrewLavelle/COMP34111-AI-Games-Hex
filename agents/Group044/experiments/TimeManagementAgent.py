import time
from copy import deepcopy

from agents.Group044.MCTS import MCTS
from agents.Group044.MCTSNode import MCTSNode, opposite
from agents.Group044.MonteCarloAgent import MonteCarloAgent

TOTAL_CLOCK = 300.0   # 5-minute clock per game
SAFETY = 0.9          # only plan to use 90% of it
CHECK_EVERY = 25      # check the clock every 25 iterations


class TimedMCTS(MCTS):
    def __init__(self, iterations, exp_constant, time_limit=None, early_stop=False):
        super().__init__(iterations, exp_constant, time_limit)
        self.early_stop = early_stop

    def search(self, board, colour):
        self.root = MCTSNode(deepcopy(board), colour, None, None, opposite(colour))
        start = time.time()

        for i in range(self.iterations):
            if i % CHECK_EVERY == 0 and i > 0:
                elapsed = time.time() - start
                # Stop if move's time budget is up
                if self.time_limit and elapsed > self.time_limit:
                    break
                # Stop if best move can no longer be overtaken
                if self.early_stop and self.decided(i, elapsed):
                    break

            node = self.select(self.root)
            if not node.is_terminal():
                node = self.expand(node)
            winner = self.simulate(node)
            self.backprop(node, winner)

        return self.best_move(self.root)

    def decided(self, i, elapsed):
        # Iterations left before we stop anyway
        left = self.iterations - i
        if self.time_limit:
            rate = i / elapsed
            left = min(left, rate * (self.time_limit - elapsed))

        visits = sorted((c.visits for c in self.root.children), reverse=True)
        if len(visits) < 2:
            return False
        # The final move is the most-visited child; each iteration adds at most
        # one visit, so if the lead is bigger than what's left, the answer is fixed
        return visits[0] - visits[1] > left


class FixedTimeAgent(MonteCarloAgent):
    """Think for a fixed number of seconds per move instead of 1000 iterations."""
    MOVE_TIME = 1.0

    def __init__(self, colour):
        super().__init__(colour)
        self.mcts = TimedMCTS(10**9, self.exp_constant, time_limit=self.MOVE_TIME)


class EarlyStopAgent(MonteCarloAgent):
    """Baseline 1000 iterations, but stop as soon as the best move is certain."""

    def __init__(self, colour):
        super().__init__(colour)
        self.mcts = TimedMCTS(self.iterations, self.exp_constant, early_stop=True)


class DynamicTimeAgent(MonteCarloAgent):
    """Split the remaining clock across the estimated number of moves left."""
    TOTAL_BUDGET = 60.0

    def __init__(self, colour):
        super().__init__(colour)
        self.mcts = TimedMCTS(10**9, self.exp_constant, early_stop=False)
        self.time_used = 0.0

    def make_move(self, turn, board, opp_move):
        start = time.time()
        empty = sum(1 for row in board.tiles for t in row if t.colour is None)
        moves_left = max(8, 0.35 * empty)   # games rarely fill the board
        remaining = self.TOTAL_BUDGET * SAFETY - self.time_used
        self.mcts.time_limit = max(0.05, remaining / moves_left)

        move = super().make_move(turn, board, opp_move)
        self.time_used += time.time() - start
        return move