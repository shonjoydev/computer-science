"""Number of simple directed graphs on V vertices (Problem 7).

Problem
-------
How many *simple* directed graphs (no parallel edges, no self-loops) are possible on
``V`` labelled vertices?

Solution
--------
There are ``V * (V - 1)`` possible edges (an ordered pair of different vertices), and
each is independently present or absent, so there are **2 ** (V * (V - 1))** graphs:
1, 1, 4, 64, 4096, ... for ``V = 0, 1, 2, 3, 4``. (Allowing self-loops adds ``V`` more
possible edges: ``2 ** (V * V)``.) The count grows doubly exponentially, which is why
graphs are never enumerated except for tiny ``V``.

``count_directed_graphs`` is the formula; ``count_by_enumeration`` lists every edge
subset (``V <= 4``) and agrees.
"""

from __future__ import annotations

from itertools import combinations

__all__ = [
    "count_by_enumeration",
    "count_directed_graphs",
]


def count_directed_graphs(v: int, self_loops: bool = False) -> int:
    """Return the number of labelled simple directed graphs on ``v`` vertices.

    Examples:
        >>> [count_directed_graphs(v) for v in range(5)]
        [1, 1, 4, 64, 4096]
        >>> count_directed_graphs(2, self_loops=True)
        16
    """
    possible = v * v if self_loops else v * (v - 1)
    return 2**possible


def count_by_enumeration(v: int) -> int:
    """Count the graphs by generating every subset of the possible edges.

    Examples:
        >>> [count_by_enumeration(v) for v in range(4)]
        [1, 1, 4, 64]
    """
    if v > 4:
        raise ValueError("limited to v <= 4")
    possible = [(a, b) for a in range(v) for b in range(v) if a != b]
    return sum(1 for size in range(len(possible) + 1) for _ in combinations(possible, size))


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
