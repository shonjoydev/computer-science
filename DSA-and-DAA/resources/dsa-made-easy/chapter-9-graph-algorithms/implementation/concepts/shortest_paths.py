"""Single-source shortest paths: BFS, Dijkstra, Bellman-Ford and DAG relaxation.

Problem
-------
Find, from a source vertex ``s``, the cheapest path to every other vertex. Weighted
graphs are dictionaries ``{u: {v: weight}}`` (``weight`` is the cost of the edge
``u -> v``; list undirected edges in both directions); unweighted graphs are
``{u: [v, ...]}``. Every function returns two dictionaries, ``dist`` and ``parent``,
that contain only the vertices **reachable** from the source (an unreachable vertex is
simply absent, instead of carrying a sentinel such as ``-1`` or ``inf``). The path to a
vertex is rebuilt with ``reconstruct_path``.

Which algorithm?
----------------
=======================  ==================  ==============================================
Graph                    Algorithm           Time
=======================  ==================  ==============================================
unweighted               ``bfs_shortest_paths``   O(V + E)
non-negative weights     ``dijkstra``             O((V + E) log V) with a binary heap
negative weights         ``bellman_ford``         O(V * E); detects negative cycles
negative weights, DAG    ``dag_shortest_paths``   O(V + E)
=======================  ==================  ==============================================

``bfs_shortest_paths``
    BFS from the source; the first time a vertex is reached is by a path with the
    fewest edges.
``dijkstra``
    Greedy: always finalise the unfinished vertex with the smallest tentative distance
    and *relax* its outgoing edges. Correct only if no edge is negative (a finalised
    vertex could otherwise still be improved), which is checked up front. An edge of
    weight ``0`` is an ordinary edge. Instead of ``decrease-key`` a better distance
    is pushed again and stale heap entries are skipped (lazy deletion).
``bellman_ford``
    Relax every edge ``V - 1`` times (a shortest path has at most ``V - 1`` edges); a
    relaxation still possible afterwards proves a negative cycle reachable from the
    source, and ``NegativeCycleError`` is raised.
``bellman_ford_queue``
    The queue-based variant described in the chapter (often called SPFA): only vertices
    whose distance just changed are re-examined. Same worst case O(V * E), usually much
    faster; a vertex entering the queue ``V`` times signals a negative cycle.
``dag_shortest_paths``
    Relax the edges of a DAG in topological order: every vertex is final when it is
    reached. Works with negative weights.
"""

from __future__ import annotations

import heapq
import itertools
from collections import deque
from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

__all__ = [
    "NegativeCycleError",
    "WeightedGraph",
    "bellman_ford",
    "bellman_ford_queue",
    "bfs_shortest_paths",
    "dag_shortest_paths",
    "dijkstra",
    "reconstruct_path",
]


V = TypeVar("V", bound=Hashable)


WeightedGraph = Mapping[V, Mapping[V, float]]
_INF = float("inf")


class NegativeCycleError(ValueError):
    """Raised when a negative-weight cycle is reachable from the source."""


def _vertices(graph: Mapping[V, Iterable]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def _topological_order(graph: WeightedGraph) -> list[V]:
    """Return the vertices in topological order (Kahn's algorithm).

    Raises:
        ValueError: If the graph has a directed cycle.
    """
    vertices = _vertices(graph)
    indegree = dict.fromkeys(vertices, 0)
    for neighbours in graph.values():
        for v in neighbours:
            indegree[v] += 1
    queue = deque(v for v in vertices if indegree[v] == 0)
    order: list[V] = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph.get(u, {}):
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    if len(order) != len(vertices):
        raise ValueError("the graph has a directed cycle")
    return order


def reconstruct_path(parent: Mapping[V, V | None], source: V, target: V) -> list[V] | None:
    """Return the path ``source -> ... -> target`` from a ``parent`` map, or None if unreachable.

    Examples:
        >>> parent = {"A": None, "C": "A", "B": "C", "E": "B"}
        >>> reconstruct_path(parent, "A", "E"), reconstruct_path(parent, "A", "A")
        (['A', 'C', 'B', 'E'], ['A'])
        >>> reconstruct_path(parent, "A", "Z") is None
        True
    """
    if target not in parent:
        return None
    path = [target]
    while path[-1] != source:
        path.append(parent[path[-1]])
    return path[::-1]


def bfs_shortest_paths(
    graph: Mapping[V, Iterable[V]], source: V
) -> tuple[dict[V, int], dict[V, V | None]]:
    """Return fewest-edge distances and parents from ``source`` (an unweighted graph).

    Examples:
        >>> g = {"A": "BD", "B": "DE", "C": "AF", "D": "FG", "E": "G", "F": "", "G": "F"}
        >>> dist, parent = bfs_shortest_paths(g, "C")
        >>> dist
        {'C': 0, 'A': 1, 'F': 1, 'B': 2, 'D': 2, 'E': 3, 'G': 3}
        >>> reconstruct_path(parent, "C", "G")
        ['C', 'A', 'D', 'G']
    """
    dist = {source: 0}
    parent: dict[V, V | None] = {source: None}
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v in graph.get(u, ()):
            if v not in dist:
                dist[v] = dist[u] + 1
                parent[v] = u
                queue.append(v)
    return dist, parent


def dijkstra(
    graph: WeightedGraph, source: V, target: V | None = None
) -> tuple[dict[V, float], dict[V, V | None]]:
    """Return shortest distances and parents from ``source`` (non-negative weights).

    With a ``target`` the search stops as soon as it is finalised, so the distances of
    other vertices may still be tentative.

    Raises:
        ValueError: If any edge weight is negative.

    Examples:
        >>> g = {"A": {"B": 4, "C": 1}, "C": {"B": 2, "D": 4}, "B": {"E": 4}, "D": {"E": 4}}
        >>> dist, parent = dijkstra(g, "A")
        >>> dist
        {'A': 0, 'B': 3, 'C': 1, 'D': 5, 'E': 7}
        >>> reconstruct_path(parent, "A", "E")
        ['A', 'C', 'B', 'E']
        >>> dijkstra({"a": {"b": 0, "c": 5}, "b": {"c": 1}}, "a")[0]   # weight 0 is an edge
        {'a': 0, 'b': 0, 'c': 1}
        >>> dijkstra({"a": {"b": -1}}, "a")
        Traceback (most recent call last):
            ...
        ValueError: Dijkstra's algorithm needs non-negative edge weights
    """
    if any(w < 0 for edges in graph.values() for w in edges.values()):
        raise ValueError("Dijkstra's algorithm needs non-negative edge weights")
    dist: dict[V, float] = {source: 0}
    parent: dict[V, V | None] = {source: None}
    finished: set[V] = set()
    counter = itertools.count(1)  # tie-breaker: vertices need not be comparable
    heap: list[tuple[float, int, V]] = [(0, 0, source)]
    while heap:
        d, _, u = heapq.heappop(heap)
        if u in finished:  # a stale entry
            continue
        finished.add(u)
        if u == target:
            break
        for v, w in graph.get(u, {}).items():
            if d + w < dist.get(v, _INF):
                dist[v] = d + w
                parent[v] = u
                heapq.heappush(heap, (d + w, next(counter), v))
    return dist, parent


def bellman_ford(graph: WeightedGraph, source: V) -> tuple[dict[V, float], dict[V, V | None]]:
    """Return shortest distances and parents from ``source``; negative weights allowed.

    Raises:
        NegativeCycleError: If a negative cycle is reachable from ``source``.

    Examples:
        >>> g = {"s": {"a": 4, "b": 5}, "a": {"c": -3}, "b": {"a": -2}, "c": {"d": 2}}
        >>> dist, parent = bellman_ford(g, "s")
        >>> dist
        {'s': 0, 'a': 3, 'b': 5, 'c': 0, 'd': 2}
        >>> reconstruct_path(parent, "s", "d")
        ['s', 'b', 'a', 'c', 'd']
        >>> bellman_ford({"a": {"b": 1}, "b": {"c": -3}, "c": {"a": 1}}, "a")
        Traceback (most recent call last):
            ...
        NegativeCycleError: a negative cycle is reachable from the source
    """
    edges = [(u, v, w) for u, neighbours in graph.items() for v, w in neighbours.items()]
    dist: dict[V, float] = {source: 0}
    parent: dict[V, V | None] = {source: None}
    for _ in range(len(_vertices(graph)) - 1):
        changed = False
        for u, v, w in edges:
            if u in dist and dist[u] + w < dist.get(v, _INF):
                dist[v] = dist[u] + w
                parent[v] = u
                changed = True
        if not changed:
            break
    for u, v, w in edges:
        if u in dist and dist[u] + w < dist.get(v, _INF):
            raise NegativeCycleError("a negative cycle is reachable from the source")
    return dist, parent


def bellman_ford_queue(
    graph: WeightedGraph, source: V
) -> tuple[dict[V, float], dict[V, V | None]]:
    """Queue-based Bellman-Ford: re-examine only vertices whose distance just improved.

    Raises:
        NegativeCycleError: If a negative cycle is reachable from ``source``.

    Examples:
        >>> g = {"s": {"a": 4, "b": 5}, "a": {"c": -3}, "b": {"a": -2}, "c": {"d": 2}}
        >>> bellman_ford_queue(g, "s")[0] == bellman_ford(g, "s")[0]
        True
        >>> bellman_ford_queue({"a": {"b": 1}, "b": {"c": -3}, "c": {"a": 1}}, "a")
        Traceback (most recent call last):
            ...
        NegativeCycleError: a negative cycle is reachable from the source
    """
    limit = len(_vertices(graph))
    dist: dict[V, float] = {source: 0}
    parent: dict[V, V | None] = {source: None}
    queue = deque([source])
    queued = {source}
    entries = {source: 1}
    while queue:
        u = queue.popleft()
        queued.discard(u)
        for v, w in graph.get(u, {}).items():
            if dist[u] + w < dist.get(v, _INF):
                dist[v] = dist[u] + w
                parent[v] = u
                if v not in queued:
                    entries[v] = entries.get(v, 0) + 1
                    if entries[v] > limit:
                        raise NegativeCycleError("a negative cycle is reachable from the source")
                    queue.append(v)
                    queued.add(v)
    return dist, parent


def dag_shortest_paths(
    graph: WeightedGraph, source: V
) -> tuple[dict[V, float], dict[V, V | None]]:
    """Return shortest distances in a DAG by relaxing edges in topological order.

    Raises:
        ValueError: If the graph has a directed cycle.

    Examples:
        >>> g = {"s": {"a": 2, "b": 6}, "a": {"b": -3}, "b": {"c": 1}}
        >>> dist, parent = dag_shortest_paths(g, "s")
        >>> dist
        {'s': 0, 'a': 2, 'b': -1, 'c': 0}
        >>> dag_shortest_paths({"a": {"b": 1}, "b": {"a": 1}}, "a")
        Traceback (most recent call last):
            ...
        ValueError: the graph has a directed cycle
    """
    order = _topological_order(graph)
    dist: dict[V, float] = {source: 0}
    parent: dict[V, V | None] = {source: None}
    for u in order:
        if u not in dist:
            continue
        for v, w in graph.get(u, {}).items():
            if dist[u] + w < dist.get(v, _INF):
                dist[v] = dist[u] + w
                parent[v] = u
    return dist, parent


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
