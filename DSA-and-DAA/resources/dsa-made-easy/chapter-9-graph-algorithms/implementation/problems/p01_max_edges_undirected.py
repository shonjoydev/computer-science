"""Maximum number of edges in a simple undirected graph (Problem 1).

Problem
-------
In an undirected *simple* graph (no self-loops, no parallel edges) with ``n`` vertices,
what is the maximum number of edges?

Solution
--------
An edge is an unordered pair of different vertices, so the maximum is the number of such
pairs: ``C(n, 2) = n * (n - 1) / 2``, reached by the **complete graph** ``K_n``. Each
vertex has at most ``n - 1`` neighbours, so the degrees add up to at most
``n * (n - 1)``, and every edge is counted by two vertices (handshake lemma).

``max_edges`` is the formula, ``count_pairs`` counts the pairs explicitly and
``complete_graph`` builds ``K_n`` (its edge count matches).
"""

from __future__ import annotations

from itertools import combinations

__all__ = [
    "complete_graph",
    "count_pairs",
    "max_edges",
]


def max_edges(n: int) -> int:
    """Return the maximum number of edges of a simple undirected graph on ``n`` vertices.

    Examples:
        >>> [max_edges(n) for n in range(7)]
        [0, 0, 1, 3, 6, 10, 15]
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    return n * (n - 1) // 2


def count_pairs(n: int) -> int:
    """Count the unordered pairs of distinct vertices one by one (the formula's meaning).

    Examples:
        >>> all(count_pairs(n) == max_edges(n) for n in range(12))
        True
    """
    return sum(1 for _ in combinations(range(n), 2))


def complete_graph(n: int) -> dict[int, list[int]]:
    """Return the complete graph ``K_n`` as an adjacency dictionary.

    Examples:
        >>> complete_graph(3)
        {0: [1, 2], 1: [0, 2], 2: [0, 1]}
        >>> sum(len(v) for v in complete_graph(5).values()) // 2 == max_edges(5)
        True
    """
    return {u: [v for v in range(n) if v != u] for u in range(n)}


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
