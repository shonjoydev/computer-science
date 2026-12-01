"""All-pairs shortest paths without negative edges (Problem 12).

Problem
-------
Find the shortest path between every pair of vertices of a weighted graph without
negative edge weights.

Solution
--------
Run **Dijkstra's algorithm from every vertex**. With a binary heap each run is
O((V + E) log V), so the total is **O(V (V + E) log V)**: for sparse graphs
(``E = O(V)``) that is O(V^2 log V), better than the O(V^3) of Floyd-Warshall
(Problem 13); for dense graphs Floyd-Warshall is simpler and comparable. Negative edges are
rejected (Dijkstra's greedy choice would be wrong).

``all_pairs_dijkstra`` returns ``{u: {v: distance}}`` with an entry only for pairs where
``v`` is reachable from ``u``.
"""

from __future__ import annotations

import heapq
import itertools
from collections.abc import Hashable, Mapping
from typing import TypeVar

__all__ = [
    "all_pairs_dijkstra",
]


V = TypeVar("V", bound=Hashable)


def _dijkstra(graph: Mapping[V, Mapping[V, float]], source: V) -> dict[V, float]:
    dist: dict[V, float] = {source: 0}
    finished: set[V] = set()
    counter = itertools.count(1)
    heap: list[tuple[float, int, V]] = [(0, 0, source)]
    while heap:
        d, _, u = heapq.heappop(heap)
        if u in finished:
            continue
        finished.add(u)
        for v, w in graph.get(u, {}).items():
            if d + w < dist.get(v, float("inf")):
                dist[v] = d + w
                heapq.heappush(heap, (d + w, next(counter), v))
    return dist


def all_pairs_dijkstra(graph: Mapping[V, Mapping[V, float]]) -> dict[V, dict[V, float]]:
    """Return the shortest distance for every ordered pair of vertices (non-negative weights).

    Raises:
        ValueError: If an edge weight is negative.

    Examples:
        >>> g = {"A": {"B": 4, "C": 1}, "C": {"B": 2, "D": 4}, "B": {"E": 4}, "D": {"E": 4}}
        >>> distances = all_pairs_dijkstra(g)
        >>> distances["A"]
        {'A': 0, 'B': 3, 'C': 1, 'D': 5, 'E': 7}
        >>> distances["C"], distances["E"]
        ({'C': 0, 'B': 2, 'D': 4, 'E': 6}, {'E': 0})
        >>> all_pairs_dijkstra({"a": {"b": -1}})
        Traceback (most recent call last):
            ...
        ValueError: negative edge weight
    """
    if any(w < 0 for edges in graph.values() for w in edges.values()):
        raise ValueError("negative edge weight")
    vertices: dict[V, None] = dict.fromkeys(graph)
    for edges in graph.values():
        for v in edges:
            vertices.setdefault(v)
    return {u: _dijkstra(graph, u) for u in vertices}


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
