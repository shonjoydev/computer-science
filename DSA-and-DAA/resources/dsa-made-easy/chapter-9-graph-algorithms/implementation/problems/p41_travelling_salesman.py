"""Travelling salesman problem (Problem 41).

Problem
-------
Given cities and the distance between every pair, find the **shortest tour that visits
every city exactly once and returns to the start**. (Allowing cities to be visited more
than once is the same problem on the *metric closure*, where each distance is replaced by the
shortest-path distance.)

Discussion
----------
TSP is **NP-hard** (its decision version is NP-complete); there is no known polynomial
algorithm. Practical approaches:

* **Exact**: ``tsp_held_karp``, the bitmask dynamic programme, runs in O(2^n * n^2) time and
  O(2^n * n) space (``n <= 15`` here), much better than the ``(n - 1)!`` tours of brute force
  (``tsp_bruteforce``, for checking).
* **2-approximation for metric instances** (distances satisfying the triangle inequality):
  ``tsp_mst_2_approximation`` builds a minimum spanning tree, visits its vertices in
  **DFS preorder** and shortcuts repeated vertices. The tree weight is at most the optimal
  tour (a tour minus one edge is a spanning tree), the full DFS walk costs twice the tree,
  and shortcuts never increase a metric distance, so the tour is **at most 2x optimal**.
  (Christofides' algorithm improves this to 1.5x.)

``euclidean_distances`` turns points into a distance matrix (a metric); ``tour_cost`` sums a
closed tour.
"""

# cspell:ignore karp

from __future__ import annotations

from itertools import pairwise, permutations
from math import dist, inf

__all__ = [
    "euclidean_distances",
    "tour_cost",
    "tsp_bruteforce",
    "tsp_held_karp",
    "tsp_mst_2_approximation",
]


def euclidean_distances(points: list[tuple[float, float]]) -> list[list[float]]:
    """Return the matrix of straight-line distances between the points.

    Examples:
        >>> euclidean_distances([(0, 0), (3, 4)])
        [[0.0, 5.0], [5.0, 0.0]]
    """
    return [[dist(p, q) for q in points] for p in points]


def tour_cost(distance: list[list[float]], tour: list[int]) -> float:
    """Return the length of a closed tour given as ``[v0, v1, ..., v0]``.

    Examples:
        >>> tour_cost([[0, 1, 4], [1, 0, 2], [4, 2, 0]], [0, 1, 2, 0])
        7
    """
    return sum(distance[a][b] for a, b in pairwise(tour))


def _relax_from(
    distance: list[list[float]],
    best: list[list[float]],
    parent: list[list[int]],
    mask: int,
    j: int,
) -> None:
    """Extend the cheapest path through ``mask`` ending at ``j`` by every unvisited city."""
    cost = best[mask][j]
    if cost == inf:
        return
    for k in range(1, len(distance)):
        if (mask >> k) & 1:
            continue
        extended = mask | (1 << k)
        candidate = cost + distance[j][k]
        if candidate < best[extended][k]:
            best[extended][k] = candidate
            parent[extended][k] = j


def _held_karp_table(distance: list[list[float]]) -> tuple[list[list[float]], list[list[int]]]:
    """Fill the subset DP: ``best[mask][j]`` is the cheapest path from city 0 through the
    cities in ``mask`` ending at ``j``, and ``parent[mask][j]`` is the city before ``j``."""
    n = len(distance)
    best = [[inf] * n for _ in range(1 << n)]
    parent = [[-1] * n for _ in range(1 << n)]
    best[1][0] = 0
    for mask in range(1, 1 << n, 2):  # only subsets that contain city 0 (the odd masks)
        for j in range(n):
            _relax_from(distance, best, parent, mask, j)
    return best, parent


def _rebuild_tour(parent: list[list[int]], full: int, last: int) -> list[int]:
    """Walk the ``parent`` table back from ``last`` and return the tour ``[0, ..., 0]``."""
    path = []
    mask, current = full, last
    while current != 0:
        path.append(current)
        previous = parent[mask][current]
        mask ^= 1 << current
        current = previous
    return [0, *reversed(path), 0]  # the path was rebuilt backwards


def tsp_held_karp(distance: list[list[float]]) -> tuple[float, list[int]]:
    """Return ``(optimal cost, tour)`` by dynamic programming over subsets (``n <= 15``).

    Examples:
        >>> square = euclidean_distances([(0, 0), (0, 1), (1, 1), (1, 0)])
        >>> cost, tour = tsp_held_karp(square)
        >>> cost, tour[0], tour[-1]
        (4.0, 0, 0)
        >>> tsp_held_karp([[0]])
        (0, [0, 0])
    """
    n = len(distance)
    if n > 15:
        raise ValueError("limited to 15 cities")
    if n == 1:
        return 0, [0, 0]
    best, parent = _held_karp_table(distance)
    full = (1 << n) - 1
    last = min(range(1, n), key=lambda j: best[full][j] + distance[j][0])
    total = best[full][last] + distance[last][0]
    return total, _rebuild_tour(parent, full, last)


def tsp_bruteforce(distance: list[list[float]]) -> tuple[float, list[int]]:
    """Return ``(optimal cost, tour)`` by trying every permutation (``n <= 9``).

    Examples:
        >>> square = euclidean_distances([(0, 0), (0, 1), (1, 1), (1, 0)])
        >>> tsp_bruteforce(square)[0]
        4.0
    """
    n = len(distance)
    if n > 9:
        raise ValueError("limited to 9 cities")
    best = (inf, [])
    for order in permutations(range(1, n)):
        tour = [0, *order, 0]
        cost = tour_cost(distance, tour)
        if cost < best[0]:
            best = (cost, tour)
    return best if n > 1 else (0, [0, 0])


def tsp_mst_2_approximation(distance: list[list[float]]) -> tuple[float, list[int]]:
    """Return a tour of cost at most twice the optimum, for *metric* distances.

    Examples:
        >>> points = [(0, 0), (4, 0), (4, 3), (0, 3), (2, 1)]
        >>> d = euclidean_distances(points)
        >>> approx_cost, approx_tour = tsp_mst_2_approximation(d)
        >>> approx_cost <= 2 * tsp_held_karp(d)[0]
        True
        >>> sorted(approx_tour[:-1]) == list(range(5)) and approx_tour[0] == approx_tour[-1]
        True
    """
    n = len(distance)
    if n == 1:
        return 0, [0, 0]
    in_tree = [False] * n  # Prim's algorithm on the complete graph, O(n^2)
    key = [inf] * n
    parent = [-1] * n
    key[0] = 0
    children: list[list[int]] = [[] for _ in range(n)]
    for _ in range(n):
        u = min((v for v in range(n) if not in_tree[v]), key=lambda v: key[v])
        in_tree[u] = True
        if parent[u] >= 0:
            children[parent[u]].append(u)
        for v in range(n):
            if not in_tree[v] and distance[u][v] < key[v]:
                key[v] = distance[u][v]
                parent[v] = u
    tour = []
    stack = [0]
    while stack:  # DFS preorder of the tree = the tour with shortcuts
        u = stack.pop()
        tour.append(u)
        stack.extend(reversed(children[u]))
    tour.append(0)
    return tour_cost(distance, tour), tour


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
