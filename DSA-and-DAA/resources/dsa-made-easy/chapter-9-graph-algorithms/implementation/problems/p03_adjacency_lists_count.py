"""Number of different adjacency lists of a graph (Problem 3).

Problem
-------
How many different adjacency lists does a graph with ``n`` vertices and ``E`` edges
have?

Solution
--------
Fix the order of the vertices (the array of lists). Each vertex ``v`` stores its
neighbours in *some* order, which can be any of the ``deg(v)!`` permutations, and the
choices are independent, so the number of different adjacency-list representations of
a given graph is

    prod over all vertices of deg(v)!

It depends on the degrees, not on ``E`` alone. (A common first guess, ``E!``, is wrong:
for the triangle ``E! = 6`` but the answer is ``2! * 2! * 2! = 8``.) With ``E`` edges the
degrees add up to ``2E``, which is what keeps the product small for sparse graphs.
Multiplying by the ``n!`` array orders would count representations that differ only
by renaming the vertices (Problem 2).

``count_adjacency_lists`` evaluates the product; ``enumerate_adjacency_lists``
generates every representation explicitly, which verifies it.
"""

from __future__ import annotations

from itertools import permutations, product
from math import factorial, prod

__all__ = [
    "count_adjacency_lists",
    "enumerate_adjacency_lists",
]


def _neighbours(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    adjacency: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adjacency[u].append(v)
        adjacency[v].append(u)
    return adjacency


def count_adjacency_lists(n: int, edges: list[tuple[int, int]]) -> int:
    """Return the product of ``deg(v)!`` over all vertices.

    Examples:
        >>> count_adjacency_lists(3, [(0, 1), (1, 2), (2, 0)])     # triangle: 2!^3
        8
        >>> count_adjacency_lists(4, [(0, 1), (0, 2), (0, 3)])     # star: 3! * 1 * 1 * 1
        6
        >>> count_adjacency_lists(3, [])
        1
    """
    return prod(factorial(len(neighbours)) for neighbours in _neighbours(n, edges))


def enumerate_adjacency_lists(
    n: int, edges: list[tuple[int, int]]
) -> set[tuple[tuple[int, ...], ...]]:
    """Return every distinct representation (a tuple of neighbour tuples, one per vertex).

    Examples:
        >>> representations = enumerate_adjacency_lists(3, [(0, 1), (1, 2), (2, 0)])
        >>> len(representations) == count_adjacency_lists(3, [(0, 1), (1, 2), (2, 0)])
        True
        >>> ((1, 2), (0, 2), (0, 1)) in representations
        True
    """
    adjacency = _neighbours(n, edges)
    choices = [list(permutations(neighbours)) for neighbours in adjacency]
    return {tuple(combination) for combination in product(*choices)}


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
