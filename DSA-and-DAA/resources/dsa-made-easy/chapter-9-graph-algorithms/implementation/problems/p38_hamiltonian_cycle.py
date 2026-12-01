"""Hamiltonian cycle (Problem 38).

Problem
-------
A **Hamiltonian cycle** visits every vertex exactly once and returns to the start. Decide
whether a graph has one.

Discussion
----------
* The problem is **NP-complete** for general graphs (so is Hamiltonian *path*): no
  polynomial algorithm is known, and no simple condition is both necessary and sufficient.
* **Necessary**: the graph is connected and every vertex has degree at least 2; there is no
  cut vertex (removing it would split the cycle).
* **Sufficient (Dirac, 1952)**: a simple graph with ``n >= 3`` vertices in which every vertex
  has degree **at least n / 2** has a Hamiltonian cycle. (Ore's condition is weaker:
  ``deg(u) + deg(v) >= n`` for every non-adjacent pair.) The converse is false: a plain
  cycle ``C_n`` has degrees 2 and a Hamiltonian cycle.
* The **Petersen graph** (10 vertices, 3-regular) is the classic graph that has Hamiltonian
  *paths* but **no Hamiltonian cycle**.

Solutions
---------
``hamiltonian_cycle_dp``
    Held-Karp bitmask dynamic programme: ``reach[S]`` is the set of vertices ``v`` such that
    a path from vertex 0 visiting exactly the set ``S`` can end at ``v``. O(2^n * n^2) time
    and O(2^n) space (``n <= 20``), far better than the ``n!`` permutations.
``hamiltonian_cycle_backtracking``
    Extends a path vertex by vertex and backs up on dead ends; exponential, but fast on
    many graphs and with very little memory.
``satisfies_dirac``
    Checks the sufficient condition (O(V)).
``petersen_graph``
    Builds the Petersen graph.

Graphs are adjacency dictionaries (undirected: both directions listed).
"""

from __future__ import annotations

__all__ = [
    "Graph",
    "hamiltonian_cycle_backtracking",
    "hamiltonian_cycle_dp",
    "petersen_graph",
    "satisfies_dirac",
]


Graph = dict[int, list[int]]


def petersen_graph() -> Graph:
    """Return the Petersen graph (outer 5-cycle, inner pentagram, five spokes).

    Examples:
        >>> g = petersen_graph()
        >>> len(g), {len(v) for v in g.values()}, sum(map(len, g.values())) // 2
        (10, {3}, 15)
    """
    edges = [(i, (i + 1) % 5) for i in range(5)]  # outer cycle 0-4
    edges += [(5 + i, 5 + (i + 2) % 5) for i in range(5)]  # inner pentagram 5-9
    edges += [(i, i + 5) for i in range(5)]  # spokes
    graph: Graph = {v: [] for v in range(10)}
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    return graph


def satisfies_dirac(graph: Graph) -> bool:
    """Return True if ``n >= 3`` and every vertex has degree at least ``n / 2`` (Dirac).

    Examples:
        >>> k4 = {u: [v for v in range(4) if v != u] for u in range(4)}
        >>> satisfies_dirac(k4), satisfies_dirac(petersen_graph())
        (True, False)
    """
    n = len(graph)
    return n >= 3 and all(2 * len(neighbours) >= n for neighbours in graph.values())


def _adjacency_masks(graph: Graph, index: dict[int, int]) -> list[int]:
    """Return, for each vertex index, the bitmask of its neighbours' indices."""
    adjacency = [0] * len(graph)
    for v, neighbours in graph.items():
        for w in neighbours:
            adjacency[index[v]] |= 1 << index[w]
    return adjacency


def _expand(adjacency: list[int], reach: list[int], mask: int) -> None:
    """Extend every path covering ``mask`` by one unvisited neighbour of its end vertex."""
    ends = reach[mask]
    for v in range(len(adjacency)):
        if (ends >> v) & 1:
            candidates = adjacency[v] & ~mask
            while candidates:
                low = candidates & -candidates  # the lowest unvisited neighbour
                reach[mask | low] |= low
                candidates ^= low


def _reach_table(adjacency: list[int]) -> list[int]:
    """Return ``reach`` where bit ``v`` of ``reach[mask]`` means a path from vertex 0 that
    covers exactly ``mask`` can end at ``v``."""
    n = len(adjacency)
    reach = [0] * (1 << n)
    reach[1] = 1
    for mask in range(1, 1 << n, 2):  # only subsets that contain vertex 0 (the odd masks)
        if reach[mask]:
            _expand(adjacency, reach, mask)
    return reach


def _recover_cycle(adjacency: list[int], reach: list[int], full: int, last: int) -> list[int]:
    """Rebuild the cycle ``[0, ..., 0]`` (as indices) by walking the path back from ``last``."""
    n = len(adjacency)
    backwards: list[int] = []  # the path is recovered from its last vertex back to vertex 0
    current, mask = last, full
    while mask != 1:
        backwards.append(current)
        previous_mask = mask ^ (1 << current)
        current = next(
            u
            for u in range(n)
            if (reach[previous_mask] >> u) & 1 and (adjacency[u] >> current) & 1
        )
        mask = previous_mask
    return [0, *reversed(backwards), 0]


def hamiltonian_cycle_dp(graph: Graph) -> list[int] | None:
    """Return a Hamiltonian cycle ``[v0, ..., v0]`` found by Held-Karp dynamic programming.

    Examples:
        >>> square = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [2, 0]}
        >>> cycle = hamiltonian_cycle_dp(square)           # either direction of the cycle is valid
        >>> cycle[0] == cycle[-1] and sorted(cycle[:-1]) == [0, 1, 2, 3]
        True
        >>> all(b in square[a] for a, b in zip(cycle, cycle[1:]))
        True
        >>> hamiltonian_cycle_dp(petersen_graph()) is None
        True
        >>> hamiltonian_cycle_dp({0: [1], 1: [0]}) is None          # fewer than 3 vertices
        True
    """
    n = len(graph)
    if n < 3:
        return None
    if n > 20:
        raise ValueError("limited to 20 vertices")
    nodes = sorted(graph)
    index = {v: i for i, v in enumerate(nodes)}
    adjacency = _adjacency_masks(graph, index)
    reach = _reach_table(adjacency)
    full = (1 << n) - 1
    closing = [v for v in range(n) if (reach[full] >> v) & 1 and adjacency[v] & 1]
    if not closing:
        return None
    cycle = _recover_cycle(adjacency, reach, full, closing[0])
    return [nodes[i] for i in cycle]


def hamiltonian_cycle_backtracking(graph: Graph) -> list[int] | None:
    """Return a Hamiltonian cycle by depth-first backtracking, or None.

    Examples:
        >>> square = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [2, 0]}
        >>> hamiltonian_cycle_backtracking(square)
        [0, 1, 2, 3, 0]
        >>> hamiltonian_cycle_backtracking(petersen_graph()) is None
        True
    """
    nodes = sorted(graph)
    n = len(nodes)
    if n < 3:
        return None
    start = nodes[0]
    path = [start]
    on_path = {start}
    stack = [iter(graph[start])]
    while stack:
        for v in stack[-1]:
            if v in on_path:
                if v == start and len(path) == n:
                    return path + [start]
                continue
            path.append(v)
            on_path.add(v)
            stack.append(iter(graph[v]))
            break
        else:
            stack.pop()
            on_path.discard(path.pop())
    return None


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
