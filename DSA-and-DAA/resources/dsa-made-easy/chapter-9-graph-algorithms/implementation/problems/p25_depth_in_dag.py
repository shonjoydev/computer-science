"""Depth of a DAG (Problem 25).

Problem
-------
Compute the depth of a directed acyclic graph: the number of edges on its **longest
path**.

Solution
--------
Process the vertices in topological order: ``depth(v) = 0`` for a source and
``depth(v) = 1 + max(depth(u) for every edge u -> v)`` otherwise; the depth of the DAG is
the largest of these values. (In a general graph the longest path is NP-hard, but a DAG's
topological order makes it a simple dynamic programme.) O(V + E). ``ValueError`` is raised
if the graph has a cycle; the depth of an empty graph is 0.

``dag_depth`` returns the number, ``longest_path`` also returns one longest path.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

__all__ = [
    "dag_depth",
    "longest_path",
]


V = TypeVar("V", bound=Hashable)


def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def longest_path(graph: Mapping[V, Iterable[V]]) -> list[V]:
    """Return one longest path of a DAG as a vertex list (empty for an empty graph).

    Raises:
        ValueError: If the graph has a directed cycle.

    Examples:
        >>> dag = {"A": ["B", "D"], "B": ["C"], "C": ["D"], "D": []}
        >>> longest_path(dag), dag_depth(dag)
        (['A', 'B', 'C', 'D'], 3)
        >>> longest_path({}), longest_path({1: []})
        ([], [1])
        >>> longest_path({1: [2], 2: [1]})
        Traceback (most recent call last):
            ...
        ValueError: the graph has a directed cycle
    """
    nodes = _vertices(graph)
    indegree = dict.fromkeys(nodes, 0)
    for successors in graph.values():
        for v in successors:
            indegree[v] += 1
    queue = deque(v for v in nodes if indegree[v] == 0)
    depth = dict.fromkeys(nodes, 0)
    best_parent: dict[V, V | None] = dict.fromkeys(nodes)
    processed = 0
    while queue:
        u = queue.popleft()
        processed += 1
        for v in graph.get(u, ()):
            if depth[u] + 1 > depth[v]:
                depth[v] = depth[u] + 1
                best_parent[v] = u
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    if processed != len(nodes):
        raise ValueError("the graph has a directed cycle")
    if not nodes:
        return []
    end = max(nodes, key=lambda v: depth[v])
    path = [end]
    while best_parent[path[-1]] is not None:
        path.append(best_parent[path[-1]])
    return path[::-1]


def dag_depth(graph: Mapping[V, Iterable[V]]) -> int:
    """Return the number of edges of the longest path in a DAG.

    Examples:
        >>> dag_depth({1: [2, 3], 2: [4], 3: [4], 4: []}), dag_depth({})
        (2, 0)
    """
    return max(len(longest_path(graph)) - 1, 0)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
