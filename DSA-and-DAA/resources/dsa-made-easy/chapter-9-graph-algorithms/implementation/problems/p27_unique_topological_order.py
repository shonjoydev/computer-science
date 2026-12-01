"""Unique topological ordering (Problem 27).

Problem
-------
Determine whether a directed graph has a **unique** topological ordering.

Solution
--------
A DAG has a unique topological order **iff** it contains a directed Hamiltonian path,
i.e. there is an edge ``(u_i, u_(i+1))`` between every two consecutive vertices of a
topological order. (If some consecutive pair ``u_i, u_(i+1)`` has no edge, the two have
no path between them in a DAG either way, so they can be swapped, giving a second order.
If all consecutive edges exist, they force the order.) Two equivalent linear-time tests:

``unique_topological_order``
    Run Kahn's algorithm: the order is unique iff the queue of in-degree-0 vertices
    **never holds more than one vertex** (every step has no choice). O(V + E).
``unique_by_hamiltonian_path``
    Compute any topological order and check the edge between every consecutive pair.
    O(V + E).

Both return the order if it is unique and ``None`` otherwise (including graphs with a
cycle, which have no order at all).
"""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable, Iterable, Mapping
from itertools import pairwise
from typing import TypeVar

__all__ = [
    "unique_by_hamiltonian_path",
    "unique_topological_order",
]


V = TypeVar("V", bound=Hashable)


def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def unique_topological_order(graph: Mapping[V, Iterable[V]]) -> list[V] | None:
    """Return the topological order if it is unique, else None.

    Examples:
        >>> unique_topological_order({1: [2], 2: [3], 3: []})
        [1, 2, 3]
        >>> unique_topological_order({1: [3], 2: [3], 3: []}) is None     # 1 and 2 can swap
        True
        >>> unique_topological_order({1: [2], 2: [1]}) is None            # a cycle: no order
        True
    """
    nodes = _vertices(graph)
    indegree = dict.fromkeys(nodes, 0)
    for successors in graph.values():
        for v in successors:
            indegree[v] += 1
    queue = deque(v for v in nodes if indegree[v] == 0)
    order: list[V] = []
    while queue:
        if len(queue) > 1:  # two vertices are ready: either could come first
            return None
        u = queue.popleft()
        order.append(u)
        for v in graph.get(u, ()):
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    return order if len(order) == len(nodes) else None


def unique_by_hamiltonian_path(graph: Mapping[V, Iterable[V]]) -> list[V] | None:
    """Return the order if consecutive vertices of a topological order are all joined by edges.

    Examples:
        >>> unique_by_hamiltonian_path({1: [2, 3], 2: [3], 3: []})
        [1, 2, 3]
        >>> unique_by_hamiltonian_path({1: [2, 3], 2: [], 3: []}) is None
        True
    """
    nodes = _vertices(graph)
    indegree = dict.fromkeys(nodes, 0)
    for successors in graph.values():
        for v in successors:
            indegree[v] += 1
    queue = deque(v for v in nodes if indegree[v] == 0)
    order: list[V] = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph.get(u, ()):
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    if len(order) != len(nodes):
        return None
    for u, v in pairwise(order, order[1:]):
        if v not in graph.get(u, ()):
            return None
    return order


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
