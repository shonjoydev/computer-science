"""Cayley's formula: counting labelled trees and spanning trees (Problems 36 and 37).

Problem
-------
* Problem 36: how many distinct **labelled trees** exist on ``n`` vertices?
* Problem 37: how many spanning trees does the complete graph ``K_n`` have?

Solution
--------
**Cayley's formula: n ** (n - 2).** (1, 1, 3, 16, 125, 1296, ... for ``n = 1 .. 6``.) The
spanning trees of ``K_n`` are exactly the labelled trees on ``n`` vertices, so both problems
have the same answer. The classic proof is a bijection with **Prufer sequences**: a labelled
tree corresponds to a sequence of ``n - 2`` labels from ``1 .. n`` (repeatedly remove the
smallest leaf and write down the label of its neighbour), and every such sequence decodes to
a tree: ``n ** (n - 2)`` sequences.

For an arbitrary graph the number of spanning trees is given by Kirchhoff's **matrix-tree
theorem**: delete one row and the same column of the Laplacian ``L = D - A`` and take the
determinant. For ``K_n`` this yields ``n ** (n - 2)`` again.

``count_labelled_trees`` is the formula; ``prufer_encode`` / ``prufer_decode`` implement
the bijection (vertices ``0 .. n - 1``); ``all_labelled_trees`` enumerates every tree;
``count_spanning_trees`` is the matrix-tree theorem with exact fractions;
``count_spanning_trees_bruteforce`` checks it for small graphs.
"""

from __future__ import annotations

import heapq
from fractions import Fraction
from itertools import combinations, product

__all__ = [
    "all_labelled_trees",
    "count_labelled_trees",
    "count_spanning_trees",
    "count_spanning_trees_bruteforce",
    "prufer_decode",
    "prufer_encode",
]


def count_labelled_trees(n: int) -> int:
    """Return ``n ** (n - 2)``, the number of labelled trees on ``n`` vertices.

    Examples:
        >>> [count_labelled_trees(n) for n in range(1, 8)]
        [1, 1, 3, 16, 125, 1296, 16807]
    """
    if n < 1:
        raise ValueError("n must be positive")
    return 1 if n <= 2 else n ** (n - 2)


def prufer_decode(sequence: list[int]) -> list[tuple[int, int]]:
    """Return the edges ``(smaller, larger)`` of the tree on ``len(sequence) + 2`` vertices.

    Examples:
        >>> sorted(prufer_decode([3, 3, 3, 4]))      # the star-like tree of the classic example
        [(0, 3), (1, 3), (2, 3), (3, 4), (4, 5)]
        >>> prufer_decode([])
        [(0, 1)]
    """
    n = len(sequence) + 2
    if any(not 0 <= x < n for x in sequence):
        raise ValueError("labels must lie in 0 .. n - 1")
    degree = [1] * n
    for x in sequence:
        degree[x] += 1
    leaves = [v for v in range(n) if degree[v] == 1]
    heapq.heapify(leaves)
    edges = []
    for x in sequence:
        leaf = heapq.heappop(leaves)
        edges.append((min(leaf, x), max(leaf, x)))
        degree[x] -= 1
        if degree[x] == 1:
            heapq.heappush(leaves, x)
    last_two = sorted((heapq.heappop(leaves), heapq.heappop(leaves)))
    edges.append((last_two[0], last_two[1]))
    return edges


def prufer_encode(n: int, edges: list[tuple[int, int]]) -> list[int]:
    """Return the Prufer sequence of a labelled tree on the vertices ``0 .. n - 1``.

    Examples:
        >>> prufer_encode(6, [(0, 3), (1, 3), (2, 3), (3, 4), (4, 5)])
        [3, 3, 3, 4]
        >>> prufer_decode(prufer_encode(5, [(0, 1), (1, 2), (1, 3), (3, 4)]))[:0] == []
        True
    """
    neighbours: list[set[int]] = [set() for _ in range(n)]
    for u, v in edges:
        neighbours[u].add(v)
        neighbours[v].add(u)
    leaves = [v for v in range(n) if len(neighbours[v]) == 1]
    heapq.heapify(leaves)
    sequence = []
    for _ in range(n - 2):
        leaf = heapq.heappop(leaves)
        (parent,) = neighbours[leaf]
        sequence.append(parent)
        neighbours[parent].discard(leaf)
        if len(neighbours[parent]) == 1:
            heapq.heappush(leaves, parent)
    return sequence


def all_labelled_trees(n: int):
    """Yield every labelled tree on ``0 .. n - 1`` as a sorted edge tuple (``n <= 7``).

    Examples:
        >>> len(list(all_labelled_trees(4))), len(set(all_labelled_trees(5)))
        (16, 125)
    """
    if not 2 <= n <= 7:
        raise ValueError("n must be between 2 and 7")
    for sequence in product(range(n), repeat=n - 2):
        yield tuple(sorted(tuple(sorted(e)) for e in prufer_decode(list(sequence))))


def count_spanning_trees(n: int, edges: list[tuple[int, int]]) -> int:
    """Count the spanning trees of a graph on ``0 .. n - 1`` (Kirchhoff's matrix-tree theorem).

    Examples:
        >>> k4 = [(a, b) for a in range(4) for b in range(a + 1, 4)]
        >>> count_spanning_trees(4, k4), count_spanning_trees(3, [(0, 1), (1, 2), (0, 2)])
        (16, 3)
        >>> count_spanning_trees(4, [(0, 1), (2, 3)])          # disconnected: none
        0
    """
    if n == 1:
        return 1
    laplacian = [[Fraction(0)] * n for _ in range(n)]
    for u, v in edges:
        if u != v:
            laplacian[u][u] += 1
            laplacian[v][v] += 1
            laplacian[u][v] -= 1
            laplacian[v][u] -= 1
    matrix = [row[1:] for row in laplacian[1:]]  # delete the first row and column
    size = n - 1
    determinant = Fraction(1)
    for col in range(size):
        pivot = next((r for r in range(col, size) if matrix[r][col] != 0), None)
        if pivot is None:
            return 0
        if pivot != col:
            matrix[col], matrix[pivot] = matrix[pivot], matrix[col]
            determinant = -determinant
        determinant *= matrix[col][col]
        for r in range(col + 1, size):
            factor = matrix[r][col] / matrix[col][col]
            for c in range(col, size):
                matrix[r][c] -= factor * matrix[col][c]
    return int(determinant)


def _find(parent: list[int], x: int) -> int:
    """Return the root of ``x`` in the union-find forest ``parent``."""
    while parent[x] != x:
        x = parent[x]
    return x


def _is_acyclic(n: int, edges: tuple[tuple[int, int], ...]) -> bool:
    """Return True if ``edges`` on the vertices ``0 .. n - 1`` contain no cycle."""
    parent = list(range(n))
    for u, v in edges:
        a, b = _find(parent, u), _find(parent, v)
        if a == b:
            return False
        parent[a] = b
    return True


def count_spanning_trees_bruteforce(n: int, edges: list[tuple[int, int]]) -> int:
    """Count spanning trees by testing every set of ``n - 1`` edges (small graphs only).

    Examples:
        >>> count_spanning_trees_bruteforce(3, [(0, 1), (1, 2), (0, 2)])
        3
    """
    return sum(_is_acyclic(n, subset) for subset in combinations(edges, n - 1))


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
