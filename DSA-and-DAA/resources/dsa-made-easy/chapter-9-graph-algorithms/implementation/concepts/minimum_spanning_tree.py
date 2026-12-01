"""Minimum spanning trees: Prim's and Kruskal's algorithms.

Problem
-------
A *spanning tree* of a connected, undirected, weighted graph is a subset of ``V - 1``
edges that connects all vertices without a cycle. A **minimum spanning tree (MST)** is
one of minimum total weight. For a graph that is not connected the answer is a
minimum spanning *forest* (one tree per component).

Two properties justify the greedy algorithms:

* **Cut property.** For any partition of the vertices into two groups, the lightest edge
  crossing it belongs to *some* MST (to *every* MST if it is the unique lightest).
* **Cycle property.** The heaviest edge of any cycle (if unique) is in no MST.

If all edge weights are distinct, the MST is unique.

Solutions
---------
``prim_mst``
    Grow one tree from a start vertex: repeatedly add the lightest edge leaving the
    tree (a binary heap of candidate edges; stale ones are skipped). Behaves like
    Dijkstra's algorithm but keys the heap by the *edge* weight instead of the path
    length. O(E log V). The graph is ``{u: {v: weight}}`` with every edge listed in both
    directions.
``kruskal_mst``
    Sort the edges by weight and keep each edge whose ends are in different components
    (tracked by a disjoint-sets structure, Chapter 8); an edge inside a component would
    close a cycle. O(E log E) (the sort dominates), the same as O(E log V).
``mst_weight``
    Sums the weights of a list of edges.

For a maximum spanning tree negate the weights (Problem 9).
"""

from __future__ import annotations

import heapq
import itertools
from collections.abc import Hashable, Iterable, Iterator, Mapping
from typing import TypeVar

__all__ = [
    "Edge",
    "kruskal_mst",
    "mst_weight",
    "prim_mst",
]


V = TypeVar("V", bound=Hashable)


Edge = tuple  # (u, v, weight)


def mst_weight(edges: Iterable[Edge]) -> float:
    """Return the total weight of ``(u, v, weight)`` edges.

    Examples:
        >>> mst_weight([("a", "b", 2), ("b", "c", 3.5)]), mst_weight([])
        (5.5, 0)
    """
    return sum(w for _, _, w in edges)


def _all_vertices(graph: Mapping[V, Mapping[V, float]]) -> list[V]:
    """Return every vertex of ``graph``, including ones that only appear as neighbours."""
    vertices: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        vertices.update(dict.fromkeys(neighbours))  # existing keys keep their position
    return list(vertices)


def _push_frontier(
    heap: list[tuple[float, int, V, V]],
    graph: Mapping[V, Mapping[V, float]],
    u: V,
    in_tree: set[V],
    counter: Iterator[int],
) -> None:
    """Push the edges from ``u`` to vertices outside the tree onto the candidate heap."""
    for v, w in graph.get(u, {}).items():
        if v not in in_tree:
            heapq.heappush(heap, (w, next(counter), u, v))


def _grow_tree(
    graph: Mapping[V, Mapping[V, float]],
    root: V,
    in_tree: set[V],
    counter: Iterator[int],
) -> list[Edge]:
    """Grow a tree from ``root`` over its component, adding its vertices to ``in_tree``."""
    in_tree.add(root)
    tree: list[Edge] = []
    heap: list[tuple[float, int, V, V]] = []
    _push_frontier(heap, graph, root, in_tree, counter)
    while heap:
        w, _, u, v = heapq.heappop(heap)
        if v in in_tree:  # stale entry: this edge would close a cycle
            continue
        in_tree.add(v)
        tree.append((u, v, w))
        _push_frontier(heap, graph, v, in_tree, counter)
    return tree


def prim_mst(graph: Mapping[V, Mapping[V, float]], start: V | None = None) -> list[Edge]:
    """Return the edges of a minimum spanning tree in the order Prim's algorithm adds them.

    With ``start`` only that vertex's component is spanned; without it every component
    gets a tree (a spanning forest).

    Examples:
        >>> edges = [("A", "C", 7), ("C", "B", 8), ("A", "D", 5), ("C", "D", 9), ("C", "E", 7),
        ...          ("B", "E", 5), ("D", "E", 15), ("E", "F", 8), ("D", "F", 6), ("E", "G", 9),
        ...          ("F", "G", 11)]                       # the chapter's example graph
        >>> graph = {}
        >>> for u, v, w in edges:
        ...     graph.setdefault(u, {})[v] = w
        ...     graph.setdefault(v, {})[u] = w
        >>> tree = prim_mst(graph, "A")
        >>> [(u + v) for u, v, _ in tree], mst_weight(tree)
        (['AD', 'DF', 'AC', 'CE', 'EB', 'EG'], 39)
        >>> prim_mst({1: {2: 1}, 2: {1: 1}, 3: {}})        # a forest: vertex 3 is alone
        [(1, 2, 1)]
    """
    roots = [start] if start is not None else _all_vertices(graph)
    in_tree: set[V] = set()
    counter = itertools.count()
    tree: list[Edge] = []
    for root in roots:
        if root not in in_tree:
            tree.extend(_grow_tree(graph, root, in_tree, counter))
    return tree


def kruskal_mst(vertices: Iterable[V], edges: Iterable[Edge]) -> list[Edge]:
    """Return the edges of a minimum spanning forest, taking edges by increasing weight.

    Ties keep the input order (the sort is stable).

    Examples:
        >>> edges = [("A", "C", 7), ("C", "B", 8), ("A", "D", 5), ("C", "D", 9), ("C", "E", 7),
        ...          ("B", "E", 5), ("D", "E", 15), ("E", "F", 8), ("D", "F", 6), ("E", "G", 9),
        ...          ("F", "G", 11)]
        >>> tree = kruskal_mst("ABCDEFG", edges)
        >>> [(u + v) for u, v, _ in tree], mst_weight(tree)     # in order of increasing weight
        (['AD', 'BE', 'DF', 'AC', 'CE', 'EG'], 39)
        >>> kruskal_mst("abc", [("a", "b", 1)])               # c is disconnected: a forest
        [('a', 'b', 1)]
    """
    parent: dict[V, V] = {v: v for v in vertices}
    size = dict.fromkeys(parent, 1)

    def find(x: V) -> V:
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path halving
            x = parent[x]
        return x

    tree: list[Edge] = []
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        root_u, root_v = find(u), find(v)
        if root_u == root_v:  # the edge would close a cycle
            continue
        if size[root_u] < size[root_v]:
            root_u, root_v = root_v, root_u
        parent[root_v] = root_u
        size[root_u] += size[root_v]
        tree.append((u, v, w))
    return tree


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
