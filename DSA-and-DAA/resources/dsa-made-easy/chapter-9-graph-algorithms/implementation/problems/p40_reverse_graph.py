"""Reversing a directed graph (Problem 40).

Problem
-------
Give an algorithm that returns the **reverse** (transpose) ``G^R`` of a directed graph ``G``:
the graph with the same vertices and every edge ``u -> v`` replaced by ``v -> u``.

Solution
--------
Scan every adjacency list of ``G`` once and, for each edge ``u -> v`` found, append ``u`` to
the list of ``v`` in the new graph: **O(V + E)** time and space with adjacency lists (O(V^2)
with a matrix, where it is simply the transposed matrix). Reversing twice gives back the
original graph. The reverse graph is the key ingredient of Kosaraju's algorithm for strongly
connected components (Problem 18) and of "who points to me?" queries (the ancestors of a
vertex are reachable from it in ``G^R``).

``reverse_graph`` handles unweighted graphs, ``reverse_weighted_graph`` keeps the weights.
"""

from __future__ import annotations

from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

__all__ = [
    "reverse_graph",
    "reverse_weighted_graph",
]


V = TypeVar("V", bound=Hashable)


def reverse_graph(graph: Mapping[V, Iterable[V]]) -> dict[V, list[V]]:
    """Return the graph with every edge reversed; every vertex (even a sink) stays a key.

    Examples:
        >>> g = {"A": ["B", "D"], "B": ["C"], "C": ["A", "D"], "D": []}
        >>> reverse_graph(g)
        {'A': ['C'], 'B': ['A'], 'C': ['B'], 'D': ['A', 'C']}
        >>> reverse_graph(reverse_graph(g)) == {k: sorted(v) for k, v in g.items()}
        True
    """
    reverse: dict[V, list[V]] = {u: [] for u in graph}
    for u, successors in graph.items():
        for v in successors:
            reverse.setdefault(v, []).append(u)
    return reverse


def reverse_weighted_graph(graph: Mapping[V, Mapping[V, float]]) -> dict[V, dict[V, float]]:
    """Return the weighted graph with every edge reversed and its weight kept.

    Examples:
        >>> reverse_weighted_graph({"a": {"b": 3}, "b": {"c": 1}, "c": {}})
        {'a': {}, 'b': {'a': 3}, 'c': {'b': 1}}
    """
    reverse: dict[V, dict[V, float]] = {u: {} for u in graph}
    for u, successors in graph.items():
        for v, w in successors.items():
            reverse.setdefault(v, {})[u] = w
    return reverse


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
