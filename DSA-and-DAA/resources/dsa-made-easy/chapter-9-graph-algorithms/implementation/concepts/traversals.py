"""Graph traversals: DFS, BFS and the DFS edge classification.

Problem
-------
Visit every vertex reachable from a start vertex exactly once, in a systematic order,
and learn the structure of the graph on the way.

Conventions
-----------
A graph is a mapping ``vertex -> neighbours`` (an adjacency list in a dictionary).
Vertices can be any hashable objects; a vertex that only appears as a neighbour counts
as a vertex with no outgoing edges. For an undirected graph list every edge in both
directions. Neighbours are visited in the order they are listed.

Solutions
---------
``dfs_recursive`` / ``dfs_iterative``
    Depth First Search goes as deep as possible along a branch and backtracks at a
    dead end. The recursive form is the textbook one; the iterative form keeps an
    explicit stack of neighbour iterators, visits the same order, and does not hit
    Python's recursion limit (the worst-case DFS stack is O(V), on a path graph).
    O(V + E) with adjacency lists (O(V^2) with a matrix).
``bfs`` / ``bfs_levels``
    Breadth First Search uses a FIFO queue and visits the vertices level by level,
    by increasing distance (in edges) from the start. O(V + E).
``traverse_all``
    The ``DFSTraversal`` / ``BFSTraversal`` of the chapter: restarts the search from
    every unvisited vertex, so it covers all connected components.
``dfs_forest``
    DFS with discovery and finish times, parents and the classification of every edge
    into **tree**, **back** (to an ancestor), **forward** (to a descendant) and
    **cross** edges. A directed graph has a cycle iff DFS finds a back edge; an
    undirected graph has only tree and back edges.
"""

from __future__ import annotations

import itertools
from collections.abc import Hashable, Iterable, Iterator, Mapping
from typing import NamedTuple, TypeVar

__all__ = [
    "DfsForest",
    "Graph",
    "bfs",
    "bfs_levels",
    "dfs_forest",
    "dfs_iterative",
    "dfs_recursive",
    "traverse_all",
    "vertices_of",
]


V = TypeVar("V", bound=Hashable)


Graph = Mapping[V, Iterable[V]]


def vertices_of(graph: Graph) -> list[V]:
    """Return every vertex (keys first, then vertices that only occur as neighbours).

    Examples:
        >>> vertices_of({"a": ["b"], "c": ["a", "d"]})
        ['a', 'c', 'b', 'd']
    """
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def dfs_recursive(graph: Graph, start: V) -> list[V]:
    """Return the vertices reachable from ``start`` in DFS (preorder) order, recursively.

    Examples:
        >>> g = {"A": "B", "B": "ACH", "C": "BDE", "D": "C", "E": "CFGH", "F": "E",
        ...      "G": "E", "H": "BE"}                      # the chapter's DFS example
        >>> dfs_recursive(g, "A")
        ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
    """
    visited: set[V] = set()
    order: list[V] = []

    def visit(u: V) -> None:
        visited.add(u)
        order.append(u)
        for v in graph.get(u, ()):
            if v not in visited:
                visit(v)

    visit(start)
    return order


def dfs_iterative(graph: Graph, start: V) -> list[V]:
    """Return the same order as :func:`dfs_recursive` using an explicit stack.

    Examples:
        >>> g = {"A": "B", "B": "ACH", "C": "BDE", "D": "C", "E": "CFGH", "F": "E",
        ...      "G": "E", "H": "BE"}
        >>> dfs_iterative(g, "A") == dfs_recursive(g, "A")
        True
        >>> path = {i: [i + 1] for i in range(100_000)}     # a recursive DFS would overflow
        >>> len(dfs_iterative(path, 0))
        100001
    """
    visited = {start}
    order = [start]
    stack = [iter(graph.get(start, ()))]
    while stack:
        for v in stack[-1]:
            if v not in visited:
                visited.add(v)
                order.append(v)
                stack.append(iter(graph.get(v, ())))
                break
        else:  # every neighbour handled: backtrack
            stack.pop()
    return order


def bfs(graph: Graph, start: V) -> list[V]:
    """Return the vertices reachable from ``start`` in BFS order.

    Examples:
        >>> g = {"A": "B", "B": "ACH", "C": "BDE", "D": "C", "E": "CFGH", "F": "E",
        ...      "G": "E", "H": "BE"}
        >>> bfs(g, "A")
        ['A', 'B', 'C', 'H', 'D', 'E', 'F', 'G']
    """
    return list(bfs_levels(graph, start))


def bfs_levels(graph: Graph, start: V) -> dict[V, int]:
    """Return ``{vertex: number of edges on a shortest path from start}`` in BFS order.

    Examples:
        >>> g = {"A": "B", "B": "ACH", "C": "BDE", "D": "C", "E": "CFGH", "F": "E",
        ...      "G": "E", "H": "BE"}
        >>> bfs_levels(g, "A")
        {'A': 0, 'B': 1, 'C': 2, 'H': 2, 'D': 3, 'E': 3, 'F': 4, 'G': 4}
    """
    from collections import deque

    level = {start: 0}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for v in graph.get(u, ()):
            if v not in level:
                level[v] = level[u] + 1
                queue.append(v)
    return level


def traverse_all(graph: Graph, method: str = "dfs") -> list[V]:
    """Visit every vertex, restarting the search in each unvisited component.

    Examples:
        >>> g = {1: [2], 2: [1], 3: [4], 4: [3], 5: []}   # three components
        >>> traverse_all(g), traverse_all(g, "bfs")
        ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5])
        >>> traverse_all(g, "idfs")
        Traceback (most recent call last):
            ...
        ValueError: method must be 'dfs' or 'bfs'
    """
    if method not in ("dfs", "bfs"):
        raise ValueError("method must be 'dfs' or 'bfs'")
    search = dfs_iterative if method == "dfs" else bfs
    visited: set[V] = set()
    order: list[V] = []
    for v in vertices_of(graph):
        if v not in visited:
            component = search(graph, v)
            visited.update(component)
            order.extend(component)
    return order


class DfsForest(NamedTuple):
    """Result of :func:`dfs_forest`."""

    discovery: dict
    finish: dict
    parent: dict
    edge_class: dict


class _DfsRun:
    """State of one DFS over a whole graph: clock, times, parents and edge classes."""

    def __init__(self, graph: Graph, directed: bool) -> None:
        self.graph = graph
        self.directed = directed
        self.clock = itertools.count(1)  # ticks at every discovery and every finish
        self.discovery: dict[V, int] = {}
        self.finish: dict[V, int] = {}
        self.parent: dict[V, V | None] = {}
        self.edge_class: dict[tuple[V, V], str] = {}

    def explore(self, root: V) -> None:
        """Run an iterative DFS from ``root`` until its whole tree is finished."""
        stack = [self._discover(root, None)]
        while stack:
            self._step(stack)

    def _discover(self, v: V, parent: V | None) -> tuple[V, Iterator[V]]:
        self.discovery[v] = next(self.clock)
        self.parent[v] = parent
        return v, iter(self.graph.get(v, ()))

    def _step(self, stack: list[tuple[V, Iterator[V]]]) -> None:
        """Advance the vertex on top of the stack: descend along a tree edge or finish it."""
        u, neighbours = stack[-1]
        for v in neighbours:
            if v not in self.discovery:
                self.edge_class[(u, v)] = "tree"
                stack.append(self._discover(v, u))
                return
            self._classify_visited(u, v)
        self.finish[u] = next(self.clock)
        stack.pop()

    def _classify_visited(self, u: V, v: V) -> None:
        """Classify the non-tree edge ``u -> v`` whose end ``v`` is already discovered."""
        if self.directed:
            self.edge_class[(u, v)] = self._directed_class(u, v)
        elif v != self.parent[u] and v not in self.finish and (v, u) not in self.edge_class:
            self.edge_class[(u, v)] = "back"  # undirected: to an ancestor, listed once

    def _directed_class(self, u: V, v: V) -> str:
        if v not in self.finish:  # v is still on the stack: an ancestor of u
            return "back"
        return "forward" if self.discovery[u] < self.discovery[v] else "cross"


def dfs_forest(graph: Graph, directed: bool = True) -> DfsForest:
    """Run DFS from every unvisited vertex; return times, parents and edge classes.

    Times count 1, 2, ... at every discovery and every finish. ``edge_class`` maps each
    edge ``(u, v)`` to ``"tree"``, ``"back"``, ``"forward"`` or ``"cross"``. For
    ``directed=False`` every edge is listed once, from its descendant end, and is
    either ``"tree"`` or ``"back"``.

    Examples:
        >>> g = {"A": "BD", "B": "C", "C": "AD", "D": ""}   # A->B->C->A, A->D, C->D
        >>> forest = dfs_forest(g)
        >>> classes = forest.edge_class
        >>> classes[("C", "A")], classes[("A", "D")], classes[("C", "D")]
        ('back', 'forward', 'tree')
        >>> forest.discovery, forest.finish
        ({'A': 1, 'B': 2, 'C': 3, 'D': 4}, {'D': 5, 'C': 6, 'B': 7, 'A': 8})
        >>> u = {"a": "bc", "b": "ac", "c": "ab"}            # an undirected triangle
        >>> sorted(dfs_forest(u, directed=False).edge_class.items())
        [(('a', 'b'), 'tree'), (('b', 'c'), 'tree'), (('c', 'a'), 'back')]
    """
    run = _DfsRun(graph, directed)
    for root in vertices_of(graph):
        if root not in run.discovery:
            run.explore(root)
    return DfsForest(run.discovery, run.finish, run.parent, run.edge_class)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
