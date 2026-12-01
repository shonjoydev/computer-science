"""Maximum number of cut vertices (Problem 15).

Problem
-------
What is the maximum number of cut vertices a connected undirected graph with ``n``
vertices can have?

Solution
--------
**n - 2** (for ``n >= 3``): in a path ``v_1 - v_2 - ... - v_n`` every vertex except the two
ends is a cut vertex. It cannot be more: a leaf of a spanning tree is never a cut vertex
of the graph, and every connected graph has at least two such vertices (two leaves of any
spanning tree, or the two farthest vertices), so at most ``n - 2`` remain. For ``n <= 2``
there are none.

``max_cut_vertices`` is the formula, ``path`` builds the extremal graph and
``max_cut_vertices_bruteforce`` checks the formula by looking at every connected graph on
``n <= 6`` vertices.
"""

from __future__ import annotations

from itertools import combinations

__all__ = [
    "max_cut_vertices",
    "max_cut_vertices_bruteforce",
    "path",
]


def max_cut_vertices(n: int) -> int:
    """Return the largest possible number of cut vertices of a connected graph on ``n`` vertices.

    Examples:
        >>> [max_cut_vertices(n) for n in range(1, 8)]
        [0, 0, 1, 2, 3, 4, 5]
    """
    return max(n - 2, 0)


def path(n: int) -> dict[int, list[int]]:
    """Return the path graph ``0 - 1 - ... - (n - 1)``.

    Examples:
        >>> path(4)
        {0: [1], 1: [0, 2], 2: [1, 3], 3: [2]}
    """
    return {i: [j for j in (i - 1, i + 1) if 0 <= j < n] for i in range(n)}


def _adjacency(vertices: set[int], edges: list[tuple[int, int]]) -> dict[int, list[int]]:
    """Return adjacency lists of the subgraph induced on ``vertices``."""
    adjacency: dict[int, list[int]] = {v: [] for v in vertices}
    for a, b in edges:
        if a in vertices and b in vertices:
            adjacency[a].append(b)
            adjacency[b].append(a)
    return adjacency


def _connected(vertices: set[int], edges: list[tuple[int, int]]) -> bool:
    """Return True if the subgraph induced on ``vertices`` is connected."""
    if not vertices:
        return True
    adjacency = _adjacency(vertices, edges)
    start = next(iter(vertices))
    seen = {start}
    stack = [start]
    while stack:
        for y in adjacency[stack.pop()]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return seen == vertices


def max_cut_vertices_bruteforce(n: int) -> int:
    """Return the maximum number of cut vertices over all connected graphs on ``n`` vertices.

    Examples:
        >>> [max_cut_vertices_bruteforce(n) for n in range(1, 6)]
        [0, 0, 1, 2, 3]
    """
    if n > 6:
        raise ValueError("limited to n <= 6")
    pairs = list(combinations(range(n), 2))
    best = 0
    everything = set(range(n))
    for mask in range(1 << len(pairs)):
        edges = [pairs[i] for i in range(len(pairs)) if mask >> i & 1]
        if not _connected(everything, edges):
            continue
        cuts = sum(1 for v in range(n) if not _connected(everything - {v}, edges))
        best = max(best, cuts)
    return best


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
