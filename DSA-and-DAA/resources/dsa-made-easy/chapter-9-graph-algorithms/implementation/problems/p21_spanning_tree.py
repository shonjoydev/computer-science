"""Spanning tree of a connected graph in O(E) (Problems 21 and 22).

Problem
-------
* Problem 21: find a spanning tree of an undirected connected graph in O(E) time.
* Problem 22: generate a BFS spanning tree.

Solution
--------
Run DFS or BFS from any vertex; the edges along which a **new** vertex is discovered (the
*tree edges*) form a spanning tree: they connect every vertex (a search reaches the whole
component) and there are no cycles (each vertex is entered once, through one edge).
That is ``V - 1`` edges. The time is O(V + E) = **O(E)**, because a connected graph has
``E >= V - 1``.

``spanning_tree_dfs``
    The DFS tree; its non-tree edges are all back edges.
``spanning_tree_bfs`` (Problem 22)
    The BFS tree; every tree path from the root is a **shortest** path in the graph, and
    the depth of a vertex is its distance from the root.

Both return the tree edges as ``(parent, child)`` pairs; for a disconnected graph the tree
covers only the start vertex's component.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

__all__ = [
    "spanning_tree_bfs",
    "spanning_tree_dfs",
]


V = TypeVar("V", bound=Hashable)


def spanning_tree_dfs(graph: Mapping[V, Iterable[V]], start: V) -> list[tuple[V, V]]:
    """Return the DFS tree edges ``(parent, child)`` of the component of ``start``.

    Examples:
        >>> g = {0: [1, 2], 1: [0, 2], 2: [0, 1, 3], 3: [2]}
        >>> spanning_tree_dfs(g, 0)
        [(0, 1), (1, 2), (2, 3)]
    """
    seen = {start}
    tree: list[tuple[V, V]] = []
    stack = [(start, iter(graph.get(start, ())))]
    while stack:
        u, neighbours = stack[-1]
        for v in neighbours:
            if v not in seen:
                seen.add(v)
                tree.append((u, v))
                stack.append((v, iter(graph.get(v, ()))))
                break
        else:
            stack.pop()
    return tree


def spanning_tree_bfs(graph: Mapping[V, Iterable[V]], start: V) -> list[tuple[V, V]]:
    """Return the BFS tree edges ``(parent, child)``; tree paths are shortest paths.

    Examples:
        >>> g = {0: [1, 2], 1: [0, 2], 2: [0, 1, 3], 3: [2]}
        >>> spanning_tree_bfs(g, 0)
        [(0, 1), (0, 2), (2, 3)]
        >>> len(spanning_tree_bfs(g, 0)) == len(g) - 1
        True
    """
    seen = {start}
    tree: list[tuple[V, V]] = []
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for v in graph.get(u, ()):
            if v not in seen:
                seen.add(v)
                tree.append((u, v))
                queue.append(v)
    return tree


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
