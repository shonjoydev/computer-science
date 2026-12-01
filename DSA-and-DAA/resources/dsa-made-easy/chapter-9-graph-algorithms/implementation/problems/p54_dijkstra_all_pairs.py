"""Does one run of Dijkstra give all-pairs shortest paths? (Problem 54).

Problem
-------
True or false: running Dijkstra's algorithm once, from a vertex ``x``, computes the shortest
paths between **all pairs** of vertices.

Solution
--------
**False.** One run computes the shortest paths from the single source ``x`` to every other
vertex. Distances between two *other* vertices ``y`` and ``z`` are not available, and cannot be
recovered from the distances from ``x``:

    A -> B (1),  B -> C (5),  A -> C (3)

From ``A``: ``dist(B) = 1``, ``dist(C) = 3``. A naive guess ``dist(B, C) = dist(C) - dist(B) = 2``
is wrong (that subtraction is only valid when ``B`` lies on a shortest path to ``C``); the true
value is 5, and from ``B`` one can reach ``A`` not at all.

All pairs needs one run **per source** (``V`` runs, O(V (V + E) log V)) or Floyd-Warshall /
Johnson (Problem 13).

``single_source`` and ``all_pairs`` run Dijkstra once and ``V`` times.
"""

from __future__ import annotations

import heapq
import itertools
from collections.abc import Hashable, Mapping
from typing import TypeVar

__all__ = [
    "all_pairs",
    "single_source",
]


V = TypeVar("V", bound=Hashable)


def single_source(graph: Mapping[V, Mapping[V, float]], source: V) -> dict[V, float]:
    """Return the shortest distance from ``source`` to every reachable vertex (Dijkstra).

    Examples:
        >>> g = {"A": {"B": 1, "C": 3}, "B": {"C": 5}, "C": {}}
        >>> single_source(g, "A")
        {'A': 0, 'B': 1, 'C': 3}
        >>> single_source(g, "B")                        # a different source: a different answer
        {'B': 0, 'C': 5}
    """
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


def all_pairs(graph: Mapping[V, Mapping[V, float]]) -> dict[V, dict[V, float]]:
    """Return the distances between all pairs by running Dijkstra from every vertex.

    Examples:
        >>> g = {"A": {"B": 1, "C": 3}, "B": {"C": 5}, "C": {}}
        >>> table = all_pairs(g)
        >>> table["A"]["C"] - table["A"]["B"], table["B"]["C"]     # the naive guess vs the truth
        (2, 5)
    """
    nodes: dict[V, None] = dict.fromkeys(graph)
    for edges in graph.values():
        for v in edges:
            nodes.setdefault(v)
    return {u: single_source(graph, u) for u in nodes}


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
