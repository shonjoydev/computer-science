"""Detect a cycle in an undirected graph (Problem 23).

Problem
-------
Check whether an undirected graph contains a cycle.

Solutions
---------
``has_cycle_dfs``
    DFS from every unvisited vertex, remembering the vertex each one was reached
    from (its parent). Meeting an **already visited vertex that is not the parent** means
    a second route to it, i.e. a cycle. (Seeing the parent again is just the edge we came
    along.) O(V + E). The graph must be simple: a parallel edge would be a 2-cycle.
``has_cycle_edge_count``
    A forest with ``c`` components has exactly ``V - c`` edges, and any additional edge
    closes a cycle. So the graph has a cycle iff ``E > V - c``. O(V + E).
``has_cycle_union_find``
    Process the edges with a disjoint-sets structure; an edge whose ends are already in
    one set closes a cycle. O(E alpha(V)), and works as edges stream in.
"""

from __future__ import annotations

from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

__all__ = [
    "has_cycle_dfs",
    "has_cycle_edge_count",
    "has_cycle_union_find",
]


V = TypeVar("V", bound=Hashable)


def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def _component_has_cycle(graph: Mapping[V, Iterable[V]], root: V, seen: set[V]) -> bool:
    """Iterative DFS over the component of ``root``; True if it meets a non-parent visited vertex.

    ``seen`` is shared between calls and gains every vertex of the component.
    """
    seen.add(root)
    stack = [(root, None, iter(graph.get(root, ())))]
    while stack:
        u, parent, neighbours = stack[-1]
        for v in neighbours:
            if v == parent:
                continue
            if v in seen:
                return True
            seen.add(v)
            stack.append((v, u, iter(graph.get(v, ()))))
            break
        else:
            stack.pop()
    return False


def has_cycle_dfs(graph: Mapping[V, Iterable[V]]) -> bool:
    """Return True if the undirected simple graph (both directions listed) has a cycle.

    Examples:
        >>> path, triangle = {1: [2], 2: [1, 3], 3: [2]}, {1: [2, 3], 2: [1, 3], 3: [1, 2]}
        >>> has_cycle_dfs(path), has_cycle_dfs(triangle)
        (False, True)
    """
    seen: set[V] = set()
    for root in _vertices(graph):
        if root not in seen and _component_has_cycle(graph, root, seen):
            return True
    return False


def has_cycle_edge_count(graph: Mapping[V, Iterable[V]]) -> bool:
    """Return True iff ``E > V - c`` (more edges than a forest with ``c`` components can have).

    Examples:
        >>> path, triangle = {1: [2], 2: [1, 3], 3: [2]}, {1: [2, 3], 2: [1, 3], 3: [1, 2]}
        >>> has_cycle_edge_count(path), has_cycle_edge_count({1: [2], 2: [1]})
        (False, False)
        >>> has_cycle_edge_count(triangle)
        True
    """
    nodes = _vertices(graph)
    edges = sum(len(list(graph.get(u, ()))) for u in nodes) // 2
    components = 0
    seen: set[V] = set()
    for root in nodes:
        if root in seen:
            continue
        components += 1
        seen.add(root)
        stack = [root]
        while stack:
            u = stack.pop()
            for v in graph.get(u, ()):
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
    return edges > len(nodes) - components


def has_cycle_union_find(vertices: Iterable[V], edges: Iterable[tuple[V, V]]) -> bool:
    """Return True if adding the edges one by one ever joins two vertices already connected.

    Examples:
        >>> open_path = [("a", "b"), ("b", "c")]
        >>> closed = open_path + [("c", "a")]
        >>> has_cycle_union_find("abc", open_path), has_cycle_union_find("abc", closed)
        (False, True)
    """
    parent: dict[V, V] = {v: v for v in vertices}

    def find(x: V) -> V:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in edges:
        a, b = find(u), find(v)
        if a == b:
            return True
        parent[a] = b
    return False


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
