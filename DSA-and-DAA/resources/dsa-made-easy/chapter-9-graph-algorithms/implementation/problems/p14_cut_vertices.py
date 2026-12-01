"""Cut vertices (articulation points) (Problem 14).

Problem
-------
A **cut vertex** of an undirected graph is a vertex whose removal disconnects the graph
(increases the number of connected components). Find all of them.

For the chapter's graph (edges ``G-C, C-B, C-D, B-A, A-D, D-E, D-F, E-F``) removing ``D``
leaves ``{E, F}`` and ``{A, B, C, G}``, and removing ``C`` cuts off ``G``: the cut vertices
are **C and D** (``A`` is not one, since ``B - C - D`` stays connected).

Solution
--------
One DFS with two numbers per vertex ``v``: ``dfsnum[v]``, its discovery number, and
``low[v]``, the smallest discovery number reachable from the subtree of ``v`` using tree
edges downward and **at most one back edge** upward. A non-root vertex ``u`` is a cut vertex
iff it has a DFS child ``v`` with ``low[v] >= dfsnum[u]`` (the subtree of ``v`` cannot
get around ``u``). The root is a cut vertex iff it has **at least two** DFS children. The
search is iterative and takes **O(V + E)** time (not O(n): every edge is looked at).

``lowlink`` computes the numbers (starting at 1, as in the chapter's figure) and
``cut_vertices`` applies the rule.
"""

# cspell:ignore lowlink

from __future__ import annotations

from collections.abc import Hashable, Iterable, Iterator, Mapping
from typing import TypeVar

__all__ = [
    "cut_vertices",
    "lowlink",
]


V = TypeVar("V", bound=Hashable)


class _Search:
    """Mutable DFS state: discovery numbers, low-link values and the DFS-tree parents."""

    def __init__(self) -> None:
        self.dfsnum: dict = {}
        self.low: dict = {}
        self.parent: dict = {}
        self.counter = 0

    def discover(self, v: Hashable, parent: Hashable | None) -> None:
        """Give ``v`` the next discovery number and record its DFS parent."""
        self.counter += 1
        self.dfsnum[v] = self.low[v] = self.counter
        self.parent[v] = parent


def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    """Return every vertex (sources and neighbours) in first-seen order."""
    vertices: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        vertices.update(dict.fromkeys(neighbours))  # existing keys keep their position
    return list(vertices)


def _step(
    graph: Mapping[V, Iterable[V]],
    search: _Search,
    stack: list[tuple[V, Iterator[V]]],
) -> None:
    """Advance the DFS by one move: descend into a new vertex, or finish the top one."""
    u, neighbours = stack[-1]
    for v in neighbours:
        if v not in search.dfsnum:
            search.discover(v, u)
            stack.append((v, iter(graph.get(v, ()))))
            return
        if v != search.parent[u]:  # a back edge (the edge to the parent is not one)
            search.low[u] = min(search.low[u], search.dfsnum[v])
    stack.pop()
    if stack:
        p = stack[-1][0]
        search.low[p] = min(search.low[p], search.low[u])


def lowlink(
    graph: Mapping[V, Iterable[V]],
) -> tuple[dict[V, int], dict[V, int], dict[V, V | None]]:
    """Return ``(dfsnum, low, parent)`` of a DFS forest of an undirected simple graph.

    Examples:
        >>> edges = "GC CB CD BA AD DE DF EF".split()
        >>> g = {}
        >>> for a, b in edges:
        ...     g.setdefault(a, []).append(b)
        ...     g.setdefault(b, []).append(a)
        >>> g = {v: sorted(g[v]) for v in sorted(g)}
        >>> dfsnum, low, parent = lowlink(g)
        >>> [(v, dfsnum[v], low[v]) for v in "ABCDEFG"]
        [('A', 1, 1), ('B', 2, 1), ('C', 3, 1), ('D', 4, 1), ('E', 5, 4), ('F', 6, 4), ('G', 7, 7)]
    """
    search = _Search()
    for root in _vertices(graph):
        if root in search.dfsnum:
            continue
        search.discover(root, None)
        stack = [(root, iter(graph.get(root, ())))]
        while stack:
            _step(graph, search, stack)
    return search.dfsnum, search.low, search.parent


def cut_vertices(graph: Mapping[V, Iterable[V]]) -> set[V]:
    """Return the set of cut vertices of an undirected simple graph.

    Examples:
        >>> g = {"A": "BD", "B": "AC", "C": "BDG", "D": "ACEF", "E": "DF", "F": "DE", "G": "C"}
        >>> sorted(cut_vertices(g))
        ['C', 'D']
        >>> cut_vertices({1: [2, 3], 2: [1, 3], 3: [1, 2]})        # a triangle has none
        set()
        >>> sorted(cut_vertices({1: [2], 2: [1, 3], 3: [2]}))     # a path: its inner vertex
        [2]
    """
    dfsnum, low, parent = lowlink(graph)
    children: dict[V, int] = {}
    cuts: set[V] = set()
    for v, p in parent.items():
        if p is None:
            continue
        children[p] = children.get(p, 0) + 1
        if parent[p] is not None and low[v] >= dfsnum[p]:
            cuts.add(p)
    cuts.update(r for r, p in parent.items() if p is None and children.get(r, 0) >= 2)
    return cuts


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
