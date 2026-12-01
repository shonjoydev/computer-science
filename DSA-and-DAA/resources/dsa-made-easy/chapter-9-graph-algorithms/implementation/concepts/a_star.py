"""A* search: Dijkstra with a sense of direction.

Problem
-------
Dijkstra's algorithm is a *blind* search: it expands vertices in every direction in
order of their distance from the source, even those that lead away from the
destination. When a single source-target pair is wanted and some estimate of the
remaining distance is available (straight-line distance on a map, Manhattan distance
on a grid), the search can be steered towards the target.

Solution
--------
``a_star``
    Order the heap by ``f(v) = g(v) + h(v)``, where ``g(v)`` is the cost of the best
    path found so far and ``h(v)`` is the *heuristic* estimate of the cost from ``v`` to
    the target. If ``h`` is **admissible** (never overestimates the true remaining cost)
    the first time the target is removed from the heap its path is optimal; a vertex is
    re-expanded whenever a cheaper path to it is found, which keeps the result correct
    even for admissible heuristics that are not *consistent*. With ``h = 0`` it is exactly
    Dijkstra's algorithm; the better ``h`` is, the fewer vertices are expanded. Worst
    case O((V + E) log V). Edge weights must be non-negative.

``a_star`` returns ``(cost, path)`` or ``None`` if the target is unreachable, and counts
nothing else; compare the number of expanded vertices of both searches with the
``expanded`` list it can fill.
"""

from __future__ import annotations

import heapq
import itertools
from collections.abc import Callable, Hashable, Mapping
from typing import TypeVar

__all__ = [
    "a_star",
]


V = TypeVar("V", bound=Hashable)


def a_star(
    graph: Mapping[V, Mapping[V, float]],
    source: V,
    target: V,
    heuristic: Callable[[V], float],
    expanded: list[V] | None = None,
) -> tuple[float, list[V]] | None:
    """Return ``(cost, path)`` of a cheapest path from ``source`` to ``target``, or None.

    ``expanded``, if given, receives every vertex taken from the heap, in order.

    Examples:
        >>> cells = {(r, c) for r in range(4) for c in range(4)} - {(1, 1), (1, 2), (2, 1)}
        >>> grid = {(r, c): {(r + dr, c + dc): 1 for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
        ...                  if (r + dr, c + dc) in cells} for r, c in cells}
        >>> manhattan = lambda cell: abs(cell[0] - 3) + abs(cell[1] - 3)
        >>> cost, path = a_star(grid, (0, 0), (3, 3), manhattan)
        >>> cost, path[0], path[-1], len(path)
        (6, (0, 0), (3, 3), 7)
        >>> blind, guided = [], []
        >>> _ = a_star(grid, (0, 0), (3, 3), lambda cell: 0, blind)       # Dijkstra
        >>> _ = a_star(grid, (0, 0), (3, 3), manhattan, guided)
        >>> len(guided) <= len(blind)
        True
        >>> a_star({"a": {}, "b": {}}, "a", "b", lambda v: 0) is None
        True
    """
    counter = itertools.count()
    best: dict[V, float] = {source: 0}
    parent: dict[V, V | None] = {source: None}
    heap = [(heuristic(source), next(counter), 0, source)]
    while heap:
        _, _, g, u = heapq.heappop(heap)
        if g > best.get(u, float("inf")):  # a stale entry
            continue
        if expanded is not None:
            expanded.append(u)
        if u == target:
            path = [u]
            while parent[path[-1]] is not None:
                path.append(parent[path[-1]])
            return g, path[::-1]
        for v, w in graph.get(u, {}).items():
            if g + w < best.get(v, float("inf")):
                best[v] = g + w
                parent[v] = u
                heapq.heappush(heap, (g + w + heuristic(v), next(counter), g + w, v))
    return None


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
