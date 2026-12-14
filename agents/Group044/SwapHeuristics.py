from src.Move import Move


_FAIR_OPENINGS = frozenset(
    {
        (0, 10),
        (1, 2), (1, 8),
        (2, 0), (2, 5), (2, 10),
        (3, 0), (3, 10),
        (4, 10),
        (5, 0), (5, 10),
        (6, 0),
        (7, 0), (7, 10),
        (8, 0), (8, 5), (8, 10),
        (9, 2), (9, 8),
        (10, 0),
    }
)

_SWAP_ROW_SPANS = (
    (0, 10, 10),
    (1, 9, 10),
    (2, 1, 9),
    (3, 0, 10),
    (4, 0, 10),
    (5, 0, 10),
    (6, 0, 10),
    (7, 0, 10),
    (8, 1, 9),
    (9, 0, 1),
    (10, 0, 0),
)
_SWAP_OPENINGS = frozenset(
    (row, column)
    for row, first_column, last_column in _SWAP_ROW_SPANS
    for column in range(first_column, last_column + 1)
) - _FAIR_OPENINGS


def fair_opening_moves(size: int) -> tuple[Move, ...]:
    """Return the fair opening moves that fit on a board of the given size."""

    return tuple(
        Move(row, column)
        for row, column in sorted(_FAIR_OPENINGS)
        if row < size and column < size
    )


def should_swap_opening(move: Move, size: int) -> bool:
    """Choose whether to swap after an opening move."""

    position = (move.x, move.y)
    if position in _SWAP_OPENINGS:
        return True
    return False
