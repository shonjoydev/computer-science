"""Topological sort.

Problem
-------
Order the vertices of a directed acyclic graph (DAG) so that for every edge
``u -> v`` the vertex ``u`` comes before ``v``. Such an order exists iff the graph has
no directed cycle; it is not unique unless the DAG has a Hamiltonian path
(Problem 27). A graph is a mapping ``vertex -> successors``.

Solutions
---------
``topological_sort_kahn`` (in-degree / queue)
    Count the in-degree of every vertex and put the vertices of in-degree 0 (no
    unmet prerequisite) in a queue. Repeatedly remove a vertex, append it to the
    order, and decrement the in-degree of its successors, queueing those that drop to
    0. If the order ends up shorter than the vertex set, the rest lies on or behind a
    cycle and ``CycleError`` is raised. O(V + E).
``topological_sort_dfs`` (reverse postorder)
    Run DFS and list the vertices in **decreasing finish time**: a vertex finishes
    only after everything reachable from it has, so it sits before all its
    successors. A back edge (an edge to a vertex that is still being explored) proves
    a cycle. Iterative, O(V + E).
``is_topological_order``
    Checks an order against the edges (used by the tests).
"""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable, Iterable, Iterator, Mapping
from typing import TypeVar

__all__ = [
    "CycleError",
    "Graph",
    "is_topological_order",
    "topological_sort_dfs",
    "topological_sort_kahn",
]


V = TypeVar("V", bound=Hashable)


Graph = Mapping[V, Iterable[V]]

_ON_STACK = 1  # DFS colour: being explored
_FINISHED = 2  # DFS colour: all successors explored
_EXHAUSTED = object()  # sentinel: a successor iterator has nothing left to explore


class CycleError(ValueError):
    """Raised when a topological order is requested for a graph with a directed cycle."""


def _vertices(graph: Graph) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for successors in graph.values():
        for v in successors:
            seen.setdefault(v)
    return list(seen)


def topological_sort_kahn(graph: Graph) -> list[V]:
    """Return a topological order using in-degrees and a queue (Kahn's algorithm).

    Raises:
        CycleError: If the graph contains a directed cycle.

    Examples:
        >>> dag = {7: [11, 8], 5: [11], 3: [8, 10], 11: [2, 9, 10], 8: [9]}   # the chapter's DAG
        >>> order = topological_sort_kahn(dag)
        >>> order
        [7, 5, 3, 11, 8, 2, 10, 9]
        >>> is_topological_order(dag, order)
        True
        >>> topological_sort_kahn({"a": ["b"], "b": ["c"], "c": ["a"]})
        Traceback (most recent call last):
            ...
        CycleError: the graph has a directed cycle
    """
    indegree = dict.fromkeys(_vertices(graph), 0)
    for successors in graph.values():
        for v in successors:
            indegree[v] += 1
    queue = deque(v for v, degree in indegree.items() if degree == 0)
    order: list[V] = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph.get(u, ()):
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    if len(order) != len(indegree):
        raise CycleError("the graph has a directed cycle")
    return order


def _next_unexplored(successors: Iterator[V], state: dict[V, int]):
    """Return the next successor not yet visited, or ``_EXHAUSTED`` if there is none.

    Raises:
        CycleError: If a successor is still on the DFS stack (a back edge).
    """
    for v in successors:
        if state.get(v) == _ON_STACK:
            raise CycleError("the graph has a directed cycle")
        if v not in state:
            return v
    return _EXHAUSTED


def _dfs_finish(graph: Graph, root: V, state: dict[V, int], finished: list[V]) -> None:
    """Iterative DFS from ``root``; append each vertex to ``finished`` when it completes."""
    state[root] = _ON_STACK
    stack = [(root, iter(graph.get(root, ())))]
    while stack:
        u, successors = stack[-1]
        v = _next_unexplored(successors, state)
        if v is _EXHAUSTED:
            state[u] = _FINISHED
            finished.append(u)
            stack.pop()
        else:
            state[v] = _ON_STACK
            stack.append((v, iter(graph.get(v, ()))))


def topological_sort_dfs(graph: Graph) -> list[V]:
    """Return a topological order as the reverse of the DFS finishing order.

    Raises:
        CycleError: If the graph contains a directed cycle.

    Examples:
        >>> dag = {7: [11, 8], 5: [11], 3: [8, 10], 11: [2, 9, 10], 8: [9]}
        >>> order = topological_sort_dfs(dag)
        >>> is_topological_order(dag, order)
        True
        >>> topological_sort_dfs({1: [2], 2: [2]})            # a self-loop is a cycle
        Traceback (most recent call last):
            ...
        CycleError: the graph has a directed cycle
    """
    state: dict[V, int] = {}
    finished: list[V] = []
    for root in _vertices(graph):
        if root not in state:
            _dfs_finish(graph, root, state, finished)
    return finished[::-1]


def is_topological_order(graph: Graph, order: list[V]) -> bool:
    """Return True if ``order`` lists every vertex once and respects every edge.

    Examples:
        >>> is_topological_order({1: [2]}, [2, 1]), is_topological_order({1: [2]}, [1, 2])
        (False, True)
        >>> is_topological_order({1: [2]}, [1])        # a vertex is missing
        False
    """
    position = {v: i for i, v in enumerate(order)}
    if len(position) != len(order) or set(position) != set(_vertices(graph)):
        return False
    return all(position[u] < position[v] for u, successors in graph.items() for v in successors)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
