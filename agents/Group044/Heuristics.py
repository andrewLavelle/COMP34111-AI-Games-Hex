from collections import deque

from src.Board import Board
from src.Colour import Colour
from src.Move import Move
from .MCTSNode import opposite
from copy import deepcopy


NEIGHBOURS = [
    (-1, 0), (-1, 1),
    (0, -1), (0, 1),
    (1, -1), (1, 0)
]


def shortest_path(board: Board, colour: Colour) -> int:
    size = board.size
    opponent = opposite(colour)

    # A finite cost representing an unreachable connection
    inf = size * size + 1

    distances = [
        [inf] * size for _ in range(size)
    ]

    queue = deque()

    # Red connects top to bottom, Blue connects left to right
    if colour == Colour.RED:
        start_cells = [(0, y) for y in range(size)]
    else:
        start_cells = [(x, 0) for x in range(size)]

    # Initialise all accessible starting cells
    for x, y in start_cells:
        tile_colour = board.tiles[x][y].colour

        if tile_colour == opponent:
            continue

        cost = 0 if tile_colour == colour else 1
        distances[x][y] = cost

        if cost == 0:
            queue.appendleft((x, y))
        else:
            queue.append((x, y))

    # Find minimum-cost paths using BFS
    while queue:
        x, y = queue.popleft()

        for dx, dy in NEIGHBOURS:
            nx, ny = x + dx, y + dy

            if not (0 <= nx < size and 0 <= ny < size):
                continue

            tile_colour = board.tiles[nx][ny].colour

            # Opponent stones cannot be traversed
            if tile_colour == opponent:
                continue

            cost = 0 if tile_colour == colour else 1
            new_distance = distances[x][y] + cost

            if new_distance < distances[nx][ny]:
                distances[nx][ny] = new_distance

                if cost == 0:
                    queue.appendleft((nx, ny))
                else:
                    queue.append((nx, ny))

    # Return the cheapest path reaching the opposite edge
    if colour == Colour.RED:
        return min(distances[size - 1])

    return min(distances[x][size - 1] for x in range(size))

def evaluate_move_optimised(board: Board, move: Move, colour: Colour) -> int:

    original_colour = board.tiles[move.x][move.y].colour

    board.set_tile_colour(move.x, move.y, colour)

    try:
        own_distance = shortest_path(board, colour)
        opp_distance = shortest_path(board, opposite(colour))

        return opp_distance - own_distance

    finally:
        board.set_tile_colour(move.x, move.y, original_colour)