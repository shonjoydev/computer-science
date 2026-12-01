"""Bridges (cut edges) (Problem 16).

Problem
-------
A **bridge** (cut edge) of an undirected graph is an edge whose removal disconnects the
graph. Find all bridges.

Solution
--------
The same DFS numbering as for cut vertices (Problem 14). A tree edge ``(u, v)``, ``u`` the
parent of ``v``, is a bridge iff the subtree of ``v`` has no back edge reaching ``u`` or
above, i.e. ``low[v] > dfsnum[u]`` (equivalently ``low[v] == dfsnum[v]``). Back edges
are never bridges: they close a cycle. **O(V + E)**, iterative. Parallel edges make an
edge a non-bridge; the graph here is simple.

An edge is a bridge iff it lies on **no cycle**; removing all bridges leaves the
2-edge-connected components.
"""

from __future__ import annotations

from collections.abc import Hashable, Iterable, Iterator, Mapping
from typing import TypeVar

__all__ = [
    "bridges",
]


V = TypeVar("V", bound=Hashable)


class _Search:
    """Mutable DFS state: discovery numbers, low-link values, parents and bridges found."""

    def __init__(self) -> None:
        self.dfsnum: dict = {}
        self.low: dict = {}
        self.parent: dict = {}
        self.found: list = []
        self.counter = 0

    def discover(self, v: Hashable, parent: Hashable | None) -> None:
        """Give ``v`` the next discovery number and record its DFS parent."""
        self.counter += 1
        self.dfsnum[v] = self.low[v] = self.counter
        self.parent[v] = parent

    def finish(self, u: Hashable, p: Hashable) -> None:
        """Fold the finished child ``u`` into its parent ``p``; record a bridge if any."""
        self.low[p] = min(self.low[p], self.low[u])
        if self.low[u] > self.dfsnum[p]:
            self.found.append((p, u))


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
        search.finish(u, stack[-1][0])


def bridges(graph: Mapping[V, Iterable[V]]) -> list[tuple[V, V]]:
    """Return the bridges of an undirected simple graph as ``(parent, child)`` DFS tree edges.

    Examples:
        >>> g = {"A": "BD", "B": "AC", "C": "BDG", "D": "ACEF", "E": "DF", "F": "DE", "G": "C"}
        >>> bridges(g)                                  # only C - G is on no cycle
        [('C', 'G')]
        >>> sorted(bridges({1: [2], 2: [1, 3], 3: [2]}))
        [(1, 2), (2, 3)]
        >>> bridges({1: [2, 3], 2: [1, 3], 3: [1, 2]})
        []
    """
    search = _Search()
    for root in _vertices(graph):
        if root in search.dfsnum:
            continue
        search.discover(root, None)
        stack = [(root, iter(graph.get(root, ())))]
        while stack:
            _step(graph, search, stack)
    return search.found


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
