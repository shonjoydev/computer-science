"""Hamiltonian path in a DAG (Problem 35).

Problem
-------
Design a linear-time O(V + E) algorithm that decides whether a directed acyclic graph has a
**Hamiltonian path** (a path visiting every vertex exactly once).

Solution
--------
(For general graphs the problem is NP-complete; a DAG makes it easy.) Compute a topological
order ``u_1, ..., u_V``. Every edge goes forward in it, so a path visits vertices in
increasing position. A path through *all* vertices must therefore use them in exactly this
order, which is possible iff the edge ``u_i -> u_(i+1)`` **exists for every consecutive pair**.
So: topological sort, then ``V - 1`` edge look-ups, O(V + E). This is the same condition as
"the topological order is unique" (Problem 27).

``hamiltonian_path_dag`` returns the path or ``None`` (also for graphs with a cycle, where
the DAG algorithm does not apply).
"""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable, Iterable, Mapping
from itertools import pairwise
from typing import TypeVar

__all__ = [
    "hamiltonian_path_dag",
]


V = TypeVar("V", bound=Hashable)


def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def hamiltonian_path_dag(graph: Mapping[V, Iterable[V]]) -> list[V] | None:
    """Return a Hamiltonian path of a DAG as a vertex list, or None if there is none.

    Examples:
        >>> hamiltonian_path_dag({1: [2, 3], 2: [3], 3: []})
        [1, 2, 3]
        >>> hamiltonian_path_dag({1: [2, 3], 2: [], 3: []}) is None     # 2 and 3 are unrelated
        True
        >>> hamiltonian_path_dag({1: [2], 2: [1]}) is None                # not a DAG
        True
        >>> hamiltonian_path_dag({}), hamiltonian_path_dag({"x": []})
        ([], ['x'])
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
    for u, v in pairwise(order):
        if v not in graph.get(u, ()):
            return None
    return order


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
