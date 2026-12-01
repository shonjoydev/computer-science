"""Graph colouring and the Four Colour Theorem (Problems 49 and 50).

Problem
-------
* Problem 49: a **k-colouring** gives each vertex one of ``k`` colours so that adjacent
  vertices differ; the **chromatic number** ``chi(G)`` is the smallest such ``k``. Discuss.
* Problem 50: the **Four Colour Theorem**: every planar graph is 4-colourable,
  ``chi(G) <= 4`` (every map can be coloured with four colours so that neighbouring regions
  differ; proved by Appel and Haken in 1976 with computer assistance).

Facts
-----
* ``chi(G) = 1`` iff there are no edges; ``chi(G) = 2`` iff the graph is bipartite and has an
  edge (no odd cycle); ``chi(K_n) = n``; an odd cycle needs 3; deciding ``chi(G) <= 3`` is
  NP-complete (and so is k-colourability for every ``k >= 3``).
* Brooks: ``chi(G) <= max degree`` except for complete graphs and odd cycles. The greedy
  colouring never needs more than ``max degree + 1`` colours.

Solutions
---------
``two_coloring``
    BFS: the graph is 2-colourable iff it is bipartite. O(V + E).
``greedy_coloring`` / ``welsh_powell``
    Give each vertex the smallest colour unused by its already-coloured neighbours; the
    Welsh-Powell order (decreasing degree) usually uses fewer colours. O(V + E), not
    optimal in general.
``is_k_colorable`` / ``chromatic_number``
    Exact backtracking search (highest-degree vertex first, no colour above the first
    unused one is tried, to avoid symmetric duplicates): exponential, for small graphs.
``wheel``
    The wheel ``W_n`` (a hub joined to an ``n``-cycle), a planar graph with chromatic number
    4 when ``n`` is odd, showing the bound of the Four Colour Theorem is tight (so is ``K_4``).

Graphs are undirected adjacency dictionaries (both directions listed).
"""

from __future__ import annotations

from collections import deque

__all__ = [
    "Graph",
    "chromatic_number",
    "greedy_coloring",
    "is_k_colorable",
    "two_coloring",
    "welsh_powell",
    "wheel",
]


Graph = dict[int, list[int]]


def wheel(n: int) -> Graph:
    """Return the wheel with an ``n``-cycle ``1 .. n`` and the hub ``0``.

    Examples:
        >>> wheel(3) == {0: [1, 2, 3], 1: [0, 2, 3], 2: [0, 1, 3], 3: [0, 1, 2]}    # K4
        True
    """
    graph: Graph = {0: list(range(1, n + 1))}
    for i in range(1, n + 1):
        graph[i] = [0, (i - 2) % n + 1, i % n + 1] if n > 2 else [0]
    return {v: sorted(set(neighbours)) for v, neighbours in graph.items()}


def two_coloring(graph: Graph) -> dict[int, int] | None:
    """Return a proper 2-colouring, or None if the graph has an odd cycle.

    Examples:
        >>> two_coloring({0: [1], 1: [0, 2], 2: [1]})
        {0: 0, 1: 1, 2: 0}
        >>> two_coloring(wheel(4)) is None
        True
    """
    colour: dict[int, int] = {}
    for root in graph:
        if root in colour:
            continue
        colour[root] = 0
        queue = deque([root])
        while queue:
            u = queue.popleft()
            for v in graph[u]:
                if v not in colour:
                    colour[v] = 1 - colour[u]
                    queue.append(v)
                elif colour[v] == colour[u]:
                    return None
    return colour


def greedy_coloring(graph: Graph, order: list[int] | None = None) -> dict[int, int]:
    """Colour the vertices in ``order`` with the smallest colour not used by a neighbour.

    Examples:
        >>> greedy_coloring({0: [1, 2], 1: [0, 2], 2: [0, 1]})
        {0: 0, 1: 1, 2: 2}
    """
    colour: dict[int, int] = {}
    for v in order if order is not None else list(graph):
        taken = {colour[u] for u in graph[v] if u in colour}
        colour[v] = next(c for c in range(len(graph) + 1) if c not in taken)
    return colour


def welsh_powell(graph: Graph) -> dict[int, int]:
    """Greedy colouring with the vertices sorted by decreasing degree.

    Examples:
        >>> colours = welsh_powell(wheel(5))
        >>> rim_and_hub = wheel(5)
        >>> proper = all(colours[u] != colours[v] for u in colours for v in rim_and_hub[u])
        >>> proper, len(set(colours.values()))
        (True, 4)
    """
    return greedy_coloring(graph, sorted(graph, key=lambda v: -len(graph[v])))


def is_k_colorable(graph: Graph, k: int) -> bool:
    """Return True if the graph has a proper colouring with at most ``k`` colours (backtracking).

    Examples:
        >>> k4 = {u: [v for v in range(4) if v != u] for u in range(4)}
        >>> is_k_colorable(k4, 3), is_k_colorable(k4, 4), is_k_colorable({}, 0)
        (False, True, True)
    """
    order = sorted(graph, key=lambda v: -len(graph[v]))
    colour: dict[int, int] = {}

    def assign(i: int, used: int) -> bool:
        if i == len(order):
            return True
        v = order[i]
        taken = {colour[u] for u in graph[v] if u in colour}
        for c in range(min(used + 1, k)):  # never open a colour more than one above the used ones
            if c not in taken:
                colour[v] = c
                if assign(i + 1, max(used, c + 1)):
                    return True
                del colour[v]
        return False

    return assign(0, 0)


def chromatic_number(graph: Graph) -> int:
    """Return the chromatic number (exact; small graphs).

    Examples:
        >>> [chromatic_number(wheel(n)) for n in (3, 4, 5, 6)]
        [4, 3, 4, 3]
        >>> chromatic_number({0: [], 1: []}), chromatic_number({})
        (1, 0)
    """
    if not graph:
        return 0
    k = 1
    while not is_k_colorable(graph, k):
        k += 1
    return k


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
