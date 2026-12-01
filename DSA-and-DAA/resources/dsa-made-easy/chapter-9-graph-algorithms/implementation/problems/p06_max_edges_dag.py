"""Maximum number of edges in a directed acyclic graph (Problem 6).

Problem
-------
What is the maximum number of edges a directed graph with ``n`` vertices can have and
still contain no directed cycle?

Solution
--------
**n * (n - 1) / 2.** For every pair of vertices at most one of the two directions can be
present (both would form a 2-cycle), which gives the bound ``C(n, 2)``. It is reached by
numbering the vertices ``0 .. n - 1`` and adding every edge ``i -> j`` with ``i < j``:
all edges point "forward", so no cycle exists (this DAG has the topological order
``0, 1, ..., n - 1`` and a Hamiltonian path).

``max_dag_edges`` is the formula, ``transitive_tournament`` builds the extremal DAG and
``max_acyclic_edges_bruteforce`` finds the maximum by trying every set of edges (``n <= 4``).
"""

from __future__ import annotations

from itertools import combinations

__all__ = [
    "max_acyclic_edges_bruteforce",
    "max_dag_edges",
    "transitive_tournament",
]


def max_dag_edges(n: int) -> int:
    """Return the maximum number of edges of an acyclic simple digraph on ``n`` vertices.

    Examples:
        >>> [max_dag_edges(n) for n in range(6)]
        [0, 0, 1, 3, 6, 10]
    """
    return n * (n - 1) // 2


def transitive_tournament(n: int) -> dict[int, list[int]]:
    """Return the DAG with every edge ``i -> j`` for ``i < j``.

    Examples:
        >>> transitive_tournament(3)
        {0: [1, 2], 1: [2], 2: []}
    """
    return {i: list(range(i + 1, n)) for i in range(n)}


def _is_acyclic(n: int, edges: tuple[tuple[int, int], ...]) -> bool:
    indegree = [0] * n
    for _, v in edges:
        indegree[v] += 1
    ready = [v for v in range(n) if indegree[v] == 0]
    removed = 0
    remaining = list(edges)
    while ready:
        u = ready.pop()
        removed += 1
        for edge in [e for e in remaining if e[0] == u]:
            remaining.remove(edge)
            indegree[edge[1]] -= 1
            if indegree[edge[1]] == 0:
                ready.append(edge[1])
    return removed == n


def max_acyclic_edges_bruteforce(n: int) -> int:
    """Return the maximum size of an edge set without a directed cycle, by exhaustive search.

    Examples:
        >>> [max_acyclic_edges_bruteforce(n) for n in range(1, 5)]
        [0, 1, 3, 6]
    """
    if n > 4:
        raise ValueError("limited to n <= 4 (2^(n(n-1)) edge sets)")
    possible = [(u, v) for u in range(n) for v in range(n) if u != v]
    best = 0
    for size in range(len(possible), 0, -1):
        if any(_is_acyclic(n, subset) for subset in combinations(possible, size)):
            best = size
            break
    return best


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
