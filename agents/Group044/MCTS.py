import random
import time
from copy import deepcopy

from src.AgentBase import AgentBase
from src.Board import Board
from src.Colour import Colour
from src.Move import Move
from agents.Group044.MCTSNode import MCTSNode, opposite
from agents.Group044.Heuristics import evaluate_move_optimised, NEIGHBOURS


def _fast_copy(board: Board) -> Board:
    """Fast board copy; falls back to deepcopy if Board(size) fails."""
    size = board.size
    try:
        new_board = Board(size)
        for x in range(size):
            col = board.tiles[x]
            new_col = new_board.tiles[x]
            for y in range(size):
                c = col[y].colour
                if c is not None:
                    new_board.set_tile_colour(x, y, c)
        return new_board
    except Exception:
        return deepcopy(board)


def _cheap_move_score(board: Board, move: Move, colour: Colour) -> float:
    """O(1) ranking used to pre-filter candidates before expensive eval.

    Rewards moves adjacent to own stones (connection-building) and slightly
    penalises moves adjacent to opponent stones (blocking potential). A small
    bias toward the far edge breaks ties on sparse boards.
    """
    size = board.size
    x, y = move.x, move.y
    score = 0.0
    for dx, dy in NEIGHBOURS:
        nx, ny = x + dx, y + dy
        if 0 <= nx < size and 0 <= ny < size:
            c = board.tiles[nx][ny].colour
            if c == colour:
                score += 2.0
            elif c is not None:
                score += 0.5
    # Tie-breaker: for RED, larger x is toward the far (bottom) edge;
    # for BLUE, larger y is toward the far (right) edge.
    if colour == Colour.RED:
        score += (size - 1 - x) * 0.1
    else:
        score += (size - 1 - y) * 0.1
    return score


class MCTS():
    ROOT_PREFILTER_TOP_K = 30
    EXPAND_CANDIDATES = 5

    def __init__(self, iterations: int, exp_constant: float, time_limit: float | None = None) -> None:
        self.iterations = iterations
        self.exp_constant = exp_constant
        self.time_limit = time_limit
        self.root: MCTSNode | None = None
        self._last_chosen_move: Move | None = None

    def _create_root(self, board: Board, colour: Colour) -> MCTSNode:
        return MCTSNode(_fast_copy(board), colour, None, None, opposite(colour))

    def _try_tree_reuse(self, opp_move: Move) -> MCTSNode | None:
        """Promote the grandchild matching (our last move, opp move) to root."""
        if self.root is None or self._last_chosen_move is None or opp_move is None:
            return None

        our_child = None
        for c in self.root.children:
            if c.move is not None and c.move.x == self._last_chosen_move.x and c.move.y == self._last_chosen_move.y:
                our_child = c
                break
        if our_child is None:
            return None

        their_child = None
        for c in our_child.children:
            if c.move is not None and c.move.x == opp_move.x and c.move.y == opp_move.y:
                their_child = c
                break
        if their_child is None:
            return None

        their_child.parent = None
        return their_child

    def _prefilter_root(self, root: MCTSNode, colour: Colour) -> None:
        """cap the root's legal moves to the top-K by heuristic.

        Uses the expensive evaluator once per search, 
        so it's a fixed overhead independent of the iteration budget.
        """
        if len(root.untried_moves) <= self.ROOT_PREFILTER_TOP_K:
            return

        scored = [(evaluate_move_optimised(root.board, m, colour), m)
                  for m in root.untried_moves]
        scored.sort(key=lambda t: t[0], reverse=True)
        root.untried_moves = [m for _, m in scored[:self.ROOT_PREFILTER_TOP_K]]

    def search(self, board: Board, colour: Colour, opp_move: Move | None = None) -> Move:
        start = time.time()

        # Tree reuse
        reused = None
        if opp_move is not None and self.root is not None:
            reused = self._try_tree_reuse(opp_move)
        root = reused if reused is not None else self._create_root(
            board, colour)
        self.root = root

        self._prefilter_root(root, colour)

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

        move = self.best_move(self.root)
        self._last_chosen_move = move
        return move

    def select(self, node: MCTSNode) -> MCTSNode:
        while not node.is_terminal():

            if node.parent is None:
                if node.untried_moves:
                    return node
            else:
                # Progressive widening elsewhere, as before.
                max_children = max(1, int(2.0*node.visits**0.5))
                if not node.is_fully_expanded() and len(node.children) < max_children:
                    return node

            if not node.children:
                return node
            node = node.best_child(self.exp_constant)

        return node

    def expand(self, node: MCTSNode) -> MCTSNode:

        untried = node.untried_moves
        if not untried:
            return node

        colour = node.player_to_move
        board = node.board

        if len(untried) <= self.EXPAND_CANDIDATES:
            candidates = list(untried)
        else:
            candidates = sorted(
                untried,
                key=lambda m: _cheap_move_score(board, m, colour),
                reverse=True,
            )[:self.EXPAND_CANDIDATES]

        move = max(candidates,
                   key=lambda m: evaluate_move_optimised(board, m, colour))

        untried.remove(move)

        new_board = _fast_copy(node.board)
        new_board.set_tile_colour(move.x, move.y, node.player_to_move)

        child = MCTSNode(new_board, opposite(
            node.player_to_move), node, move, node.player_to_move)

        node.children.append(child)

        return child

    def simulate(self, node: MCTSNode) -> Colour:
        """Heuristic-biased playout.       
                Move priorities:      
                  - 40%: contested cells (adjacent to BOTH colours)
                  - 40%: own-adjacent cells
                  - 15%: opponent-adjacent cells
                  -  5%: uniform random
                """
        if node.is_terminal():
            return Colour.RED if node.board.has_ended(Colour.RED) else Colour.BLUE

        board = _fast_copy(node.board)
        size = board.size
        colour = node.player_to_move

        # build empty set and adjacency sets
        empty: set[tuple[int, int]] = set()
        good: dict[Colour, set[tuple[int, int]]] = {
            Colour.RED: set(), Colour.BLUE: set(),
        }

        for x in range(size):
            for y in range(size):
                if board.tiles[x][y].colour is None:
                    empty.add((x, y))
                else:
                    # Existing stone contributes its empty neighbours
                    stone_colour = board.tiles[x][y].colour
                    for dx, dy in NEIGHBOURS:
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < size and 0 <= ny < size \
                                and board.tiles[nx][ny].colour is None:
                            good[stone_colour].add((nx, ny))

        def add_good_from(x: int, y: int, c: Colour) -> None:
            for dx, dy in NEIGHBOURS:
                nx, ny = x + dx, y + dy
                if 0 <= nx < size and 0 <= ny < size \
                        and board.tiles[nx][ny].colour is None:
                    good[c].add((nx, ny))

        # playout loop
        max_moves = size * size  # safety cap — reached only on a full board
        steps = 0

        while empty and steps < max_moves:
            own = good[colour]
            opp_good = good[opposite(colour)]

            # Weighted fall-through selection
            r = random.random()
            chosen = None

            if r < 0.40:
                contested = list(own & opp_good)
                if contested:
                    chosen = random.choice(contested)

            if chosen is None and r < 0.80:
                own_list = list(own)
                if own_list:
                    chosen = random.choice(own_list)

            if chosen is None and r < 0.95:
                opp_list = list(opp_good)
                if opp_list:
                    chosen = random.choice(opp_list)

            if chosen is None:
                chosen = random.choice(tuple(empty))

            x, y = chosen
            board.set_tile_colour(x, y, colour)
            empty.discard(chosen)
            own.discard(chosen)
            opp_good.discard(chosen)

            # Early stop — crucial for speed
            if board.has_ended(colour):
                return colour

            add_good_from(x, y, colour)
            colour = opposite(colour)
            steps += 1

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
