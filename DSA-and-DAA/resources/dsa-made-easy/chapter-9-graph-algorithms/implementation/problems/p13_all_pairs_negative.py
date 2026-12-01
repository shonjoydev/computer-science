"""All-pairs shortest paths with negative edges (Problem 13).

Problem
-------
Solve the all-pairs shortest path problem for a weighted graph that may contain
negative edge weights (but no negative-weight cycle).

Solutions
---------
``floyd_warshall`` (dynamic programming, O(V^3))
    ``d_k(i, j)`` is the shortest path from ``i`` to ``j`` using only the first ``k``
    vertices as intermediates: ``d_k(i, j) = min(d_(k-1)(i, j), d_(k-1)(i, k) + d_(k-1)(k, j))``.
    Three nested loops, O(V^3) time and O(V^2) space; a negative value on the diagonal
    (``d(i, i) < 0``) proves a negative cycle. A ``next_hop`` table rebuilds the paths.
``johnson`` (reweighting, O(V E log V))
    Add a source connected to every vertex by 0-weight edges and run Bellman-Ford to get
    a potential ``h(v)`` for each vertex. The reweighted edges ``w'(u, v) = w(u, v) + h(u) -
    h(v)`` are all **non-negative** and every path between two vertices changes by the same
    amount, ``h(source) - h(target)``, so shortest paths are unchanged. Dijkstra from every
    vertex then solves the problem; the true distance is ``d'(u, v) - h(u) + h(v)``. Better
    than Floyd-Warshall for sparse graphs.

Both raise ``NegativeCycleError`` and return ``{u: {v: distance}}`` with entries only for
reachable pairs.
"""

from __future__ import annotations

import heapq
import itertools
from collections.abc import Hashable, Mapping
from typing import TypeVar

__all__ = [
    "NegativeCycleError",
    "floyd_warshall",
    "johnson",
    "path_from_next_hop",
]


V = TypeVar("V", bound=Hashable)


class NegativeCycleError(ValueError):
    """Raised when the graph contains a negative-weight cycle."""


def _vertices(graph: Mapping[V, Mapping[V, float]]) -> list[V]:
    """Return every vertex (sources and targets) in first-seen order."""
    vertices: dict[V, None] = dict.fromkeys(graph)
    for edges in graph.values():
        vertices.update(dict.fromkeys(edges))  # existing keys keep their position
    return list(vertices)


def _initial_tables(
    graph: Mapping[V, Mapping[V, float]], nodes: list[V]
) -> tuple[dict[V, dict[V, float]], dict[V, dict[V, V]]]:
    """Return the distance matrix and next-hop table seeded from the direct edges."""
    inf = float("inf")
    dist = {u: {v: (0 if u == v else inf) for v in nodes} for u in nodes}
    hop: dict[V, dict[V, V]] = {u: {} for u in nodes}
    for u, edges in graph.items():
        for v, w in edges.items():
            if w < dist[u][v]:
                dist[u][v] = w
                hop[u][v] = v
    return dist, hop


def _relax_through(
    dist: dict[V, dict[V, float]], hop: dict[V, dict[V, V]], nodes: list[V], k: V
) -> None:
    """Allow ``k`` as an intermediate vertex: one Floyd-Warshall round."""
    inf = float("inf")
    row_k = dist[k]
    for i in nodes:
        d_ik = dist[i][k]
        if d_ik == inf:
            continue
        row_i = dist[i]
        for j in nodes:
            if d_ik + row_k[j] < row_i[j]:
                row_i[j] = d_ik + row_k[j]
                hop[i][j] = hop[i][k]


def floyd_warshall(
    graph: Mapping[V, Mapping[V, float]],
) -> tuple[dict[V, dict[V, float]], dict[V, dict[V, V]]]:
    """Return ``(dist, next_hop)``; ``next_hop[u][v]`` is the vertex after ``u`` on a shortest path.

    Raises:
        NegativeCycleError: If the graph has a negative cycle.

    Examples:
        >>> g = {"a": {"b": 3, "c": 8, "e": -4}, "b": {"d": 1, "e": 7}, "c": {"b": 4},
        ...      "d": {"a": 2, "c": -5}, "e": {"d": 6}}
        >>> dist, hop = floyd_warshall(g)
        >>> [dist["a"][v] for v in "abcde"]
        [0, 1, -3, 2, -4]
        >>> path_from_next_hop(hop, "a", "c")
        ['a', 'e', 'd', 'c']
        >>> floyd_warshall({"x": {"y": 1}, "y": {"x": -3}})
        Traceback (most recent call last):
            ...
        NegativeCycleError: the graph has a negative cycle
    """
    nodes = _vertices(graph)
    dist, hop = _initial_tables(graph, nodes)
    for k in nodes:
        _relax_through(dist, hop, nodes, k)
    if any(dist[v][v] < 0 for v in nodes):
        raise NegativeCycleError("the graph has a negative cycle")
    inf = float("inf")
    finite = {u: {v: d for v, d in row.items() if d < inf} for u, row in dist.items()}
    return finite, hop


def path_from_next_hop(hop: Mapping[V, Mapping[V, V]], u: V, v: V) -> list[V] | None:
    """Rebuild the shortest path ``u -> v`` from a ``next_hop`` table (None if unreachable)."""
    if u == v:
        return [u]
    if v not in hop[u]:
        return None
    path = [u]
    while u != v:
        u = hop[u][v]
        path.append(u)
    return path


def _relax_all_edges(graph: Mapping[V, Mapping[V, float]], potential: dict[V, float]) -> bool:
    """Run one Bellman-Ford pass over every edge; return True if any value improved."""
    changed = False
    for u, edges in graph.items():
        for v, w in edges.items():
            if potential[u] + w < potential[v]:
                potential[v] = potential[u] + w
                changed = True
    return changed


def _bellman_ford_potentials(
    graph: Mapping[V, Mapping[V, float]], nodes: list[V]
) -> dict[V, float]:
    """Return potentials ``h(v)`` from a virtual 0-weight source; raise on a negative cycle."""
    potential: dict[V, float] = dict.fromkeys(nodes, 0)
    for _ in range(len(nodes)):
        if not _relax_all_edges(graph, potential):
            return potential
    if _relax_all_edges(graph, potential):  # still improving after |V| rounds
        raise NegativeCycleError("the graph has a negative cycle")
    return potential


def _dijkstra_reweighted(
    graph: Mapping[V, Mapping[V, float]], source: V, potential: Mapping[V, float]
) -> dict[V, float]:
    """Return true distances from ``source`` using Dijkstra on the reweighted edges."""
    counter = itertools.count(1)  # tie-breaker so vertices are never compared
    dist: dict[V, float] = {source: 0}
    finished: set[V] = set()
    heap: list[tuple[float, int, V]] = [(0, 0, source)]
    while heap:
        d, _, u = heapq.heappop(heap)
        if u in finished:
            continue
        finished.add(u)
        for v, w in graph.get(u, {}).items():
            candidate = d + w + potential[u] - potential[v]
            if candidate < dist.get(v, float("inf")):
                dist[v] = candidate
                heapq.heappush(heap, (candidate, next(counter), v))
    return {v: d - potential[source] + potential[v] for v, d in dist.items()}


def johnson(graph: Mapping[V, Mapping[V, float]]) -> dict[V, dict[V, float]]:
    """Return all-pairs shortest distances with Johnson's reweighting algorithm.

    Raises:
        NegativeCycleError: If the graph has a negative cycle.

    Examples:
        >>> g = {"a": {"b": 3, "c": 8, "e": -4}, "b": {"d": 1, "e": 7}, "c": {"b": 4},
        ...      "d": {"a": 2, "c": -5}, "e": {"d": 6}}
        >>> johnson(g) == floyd_warshall(g)[0]
        True
        >>> johnson({"x": {"y": 1}, "y": {"x": -3}})
        Traceback (most recent call last):
            ...
        NegativeCycleError: the graph has a negative cycle
    """
    nodes = _vertices(graph)
    potential = _bellman_ford_potentials(graph, nodes)
    return {s: _dijkstra_reweighted(graph, s, potential) for s in nodes}


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
