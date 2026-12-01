"""Detect a cycle in a directed graph (Problem 24).

Problem
-------
Check whether a directed graph is acyclic (a DAG), and find a cycle if it is not.

Why the undirected rule fails
-----------------------------
In an undirected graph (or a tree) "meeting a visited vertex" signals a cycle. In a
*directed* graph a vertex may legitimately be reached by two routes (``A -> B -> D`` and
``A -> D``) without any cycle, so a plain visited flag gives false alarms.

Solution
--------
Three-colour DFS: **white** (unvisited), **gray** (on the current DFS path, still exploring
its descendants), **black** (finished). An edge to a **gray** vertex is a *back edge*: the
vertex is an ancestor of the current one, so there is a path from it to the current vertex
and now an edge back: a cycle. An edge to a black vertex is fine (all of that vertex's
descendants were explored without finding the current vertex). The directed graph has a
cycle iff DFS finds a back edge. O(V + E), iterative.

``has_cycle_directed`` answers yes/no; ``find_cycle_directed`` returns the cycle as a
closed vertex list.
"""

from __future__ import annotations

from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

__all__ = [
    "find_cycle_directed",
    "has_cycle_directed",
]


V = TypeVar("V", bound=Hashable)

_GRAY = 1  # on the current DFS path, still exploring its descendants
_BLACK = 2  # finished


def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def _find_cycle_from(
    graph: Mapping[V, Iterable[V]], root: V, state: dict[V, int]
) -> list[V] | None:
    """Iterative DFS from ``root``; return a cycle through the current path, or None.

    ``state`` holds the colour of every vertex seen so far and is shared between calls, so a
    vertex finished from an earlier root is never explored again.
    """
    state[root] = _GRAY
    path = [root]
    stack = [iter(graph.get(root, ()))]
    while stack:
        for v in stack[-1]:
            if state.get(v) == _GRAY:  # a back edge: the cycle is the path from v onwards
                return path[path.index(v) :] + [v]
            if v not in state:
                state[v] = _GRAY
                path.append(v)
                stack.append(iter(graph.get(v, ())))
                break
        else:
            state[path.pop()] = _BLACK
            stack.pop()
    return None


def find_cycle_directed(graph: Mapping[V, Iterable[V]]) -> list[V] | None:
    """Return a directed cycle as ``[v0, v1, ..., v0]``, or None if the graph is acyclic.

    Examples:
        >>> find_cycle_directed({"A": ["B", "D"], "B": ["C"], "C": ["A", "D"], "D": []})
        ['A', 'B', 'C', 'A']
        >>> two_routes = {"A": ["B", "D"], "B": ["D"], "D": []}      # reaches D twice, no cycle
        >>> find_cycle_directed(two_routes) is None
        True
        >>> find_cycle_directed({1: [1]})
        [1, 1]
    """
    state: dict[V, int] = {}
    for root in _vertices(graph):
        if root not in state:
            cycle = _find_cycle_from(graph, root, state)
            if cycle is not None:
                return cycle
    return None


def has_cycle_directed(graph: Mapping[V, Iterable[V]]) -> bool:
    """Return True if the directed graph contains a cycle.

    Examples:
        >>> has_cycle_directed({1: [2], 2: [3], 3: [1]}), has_cycle_directed({1: [2, 3], 2: [3]})
        (True, False)
    """
    return find_cycle_directed(graph) is not None


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
