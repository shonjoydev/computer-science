"""Dijkstra's algorithm versus Prim's algorithm (Problem 39).

Problem
-------
What is the difference between Dijkstra's and Prim's algorithms?

Solution
--------
Both grow a tree from a start vertex, repeatedly taking the cheapest candidate from a
priority queue and adding its endpoint. They differ in **what "cheapest" means**:

* **Dijkstra** keys an edge ``(u, v)`` by the *total path length* ``dist[u] + w(u, v)``:
  it builds a **shortest-path tree** that minimises the distance from the source to every
  vertex.
* **Prim** keys the edge by its own weight ``w(u, v)``: it builds a **minimum spanning
  tree** that minimises the total weight of the tree.

The two trees are in general different (and have different total weights). For the
triangle ``A-B = 2``, ``B-C = 2``, ``A-C = 3``: the shortest-path tree from ``A`` uses
``A-B`` and ``A-C`` (weight 5) because the direct edge to ``C`` costs 3 < 4, while the
MST uses ``A-B`` and ``B-C`` (weight 4). Dijkstra also needs a *directed or undirected*
graph with non-negative weights and a source; Prim needs an undirected graph.

``greedy_tree`` is **one** function with a single switch, so the only difference is
visible: the line computing the heap key.
"""

from __future__ import annotations

import heapq
import itertools
from collections.abc import Hashable, Mapping
from typing import TypeVar

__all__ = [
    "greedy_tree",
]


V = TypeVar("V", bound=Hashable)


def greedy_tree(
    graph: Mapping[V, Mapping[V, float]], start: V, algorithm: str = "dijkstra"
) -> tuple[dict[V, V | None], float]:
    """Return ``(parent map, total weight of the tree edges)`` of Dijkstra's or Prim's tree.

    Examples:
        >>> g = {"A": {"B": 2, "C": 3}, "B": {"A": 2, "C": 2}, "C": {"A": 3, "B": 2}}
        >>> greedy_tree(g, "A", "dijkstra")
        ({'A': None, 'B': 'A', 'C': 'A'}, 5)
        >>> greedy_tree(g, "A", "prim")
        ({'A': None, 'B': 'A', 'C': 'B'}, 4)
        >>> greedy_tree(g, "A", "kruskal")
        Traceback (most recent call last):
            ...
        ValueError: algorithm must be 'dijkstra' or 'prim'
    """
    if algorithm not in ("dijkstra", "prim"):
        raise ValueError("algorithm must be 'dijkstra' or 'prim'")
    counter = itertools.count()
    parent: dict[V, V | None] = {start: None}
    dist: dict[V, float] = {start: 0}
    total: float = 0
    heap: list[tuple[float, int, V, V]] = []

    def offer(u: V) -> None:
        for v, w in graph.get(u, {}).items():
            if v not in parent:
                key = dist[u] + w if algorithm == "dijkstra" else w  # the ONLY difference
                heapq.heappush(heap, (key, next(counter), u, v))

    offer(start)
    while heap:
        _, _, u, v = heapq.heappop(heap)
        if v in parent:
            continue
        parent[v] = u
        w = graph[u][v]
        dist[v] = dist[u] + w
        total += w
        offer(v)
    return parent, total


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
