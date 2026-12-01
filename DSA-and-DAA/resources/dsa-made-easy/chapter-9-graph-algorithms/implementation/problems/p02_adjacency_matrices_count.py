"""Number of different adjacency matrices of a graph (Problem 2).

Problem
-------
How many different adjacency matrices does a graph with ``n`` vertices have?

Solution
--------
The matrix depends on the order in which the vertices are numbered. There are ``n!``
orderings, so there are **at most n!** matrices. Two orderings give the same matrix
exactly when they differ by an *automorphism* of the graph (a relabelling that keeps
all edges), so the exact count is ``n! / |Aut(G)|``: ``n!`` for a graph without
symmetries, 1 for the complete graph or the empty graph.

``max_matrices`` is the bound ``n!``; ``count_distinct_matrices`` tries every ordering
and counts the different matrices (feasible for ``n <= 8``); ``automorphisms`` counts
the symmetries, which explains the quotient.
"""

from __future__ import annotations

from itertools import permutations
from math import factorial

__all__ = [
    "automorphisms",
    "count_distinct_matrices",
    "max_matrices",
]


_Edges = list[tuple[int, int]]


def max_matrices(n: int) -> int:
    """Return the upper bound ``n!`` on the number of adjacency matrices.

    Examples:
        >>> [max_matrices(n) for n in range(6)]
        [1, 1, 2, 6, 24, 120]
    """
    return factorial(n)


def _matrix(order: tuple[int, ...], edges: _Edges) -> tuple[tuple[int, ...], ...]:
    position = {vertex: i for i, vertex in enumerate(order)}
    n = len(order)
    matrix = [[0] * n for _ in range(n)]
    for u, v in edges:
        matrix[position[u]][position[v]] = matrix[position[v]][position[u]] = 1
    return tuple(map(tuple, matrix))


def count_distinct_matrices(n: int, edges: _Edges) -> int:
    """Count the distinct adjacency matrices over all ``n!`` vertex orderings.

    Examples:
        >>> path = [(0, 1), (1, 2)]                       # a - b - c: 3 distinct matrices
        >>> count_distinct_matrices(3, path), max_matrices(3)
        (3, 6)
        >>> count_distinct_matrices(4, [(u, v) for u in range(4) for v in range(u)])   # K4
        1
        >>> count_distinct_matrices(4, [])                # no edges
        1
        >>> count_distinct_matrices(4, [(0, 1), (1, 2), (2, 3)])    # path P4
        12
    """
    if n > 8:
        raise ValueError("this brute-force count is limited to n <= 8")
    return len({_matrix(order, edges) for order in permutations(range(n))})


def automorphisms(n: int, edges: _Edges) -> int:
    """Count the relabellings of the vertices that map the edge set to itself.

    Examples:
        >>> automorphisms(3, [(0, 1), (1, 2)])
        2
        >>> n, e = 4, [(0, 1), (1, 2), (2, 3)]
        >>> factorial(n) // automorphisms(n, e) == count_distinct_matrices(n, e)
        True
    """
    edge_set = {frozenset(e) for e in edges}
    return sum(
        1
        for p in permutations(range(n))
        if {frozenset((p[u], p[v])) for u, v in edges} == edge_set
    )


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
