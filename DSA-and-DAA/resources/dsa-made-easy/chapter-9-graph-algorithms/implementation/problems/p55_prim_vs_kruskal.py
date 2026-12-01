"""Can Prim's and Kruskal's algorithms give different trees? (Problem 55).

Problem
-------
True or false: Prim's and Kruskal's algorithms may compute **different** minimum spanning
trees when run on the same graph.

Solution
--------
**True.** Both are correct, so the trees have the **same total weight**, but when several edges
have equal weights the MST is not unique and each algorithm resolves ties in its own way
(Kruskal by the order of equal edges in its sorted list, Prim by the start vertex and the
order in which candidate edges enter the heap). If all edge weights are **distinct** the MST
is unique and both algorithms must return it.

Example: the triangle ``A-B``, ``B-C``, ``A-C`` with all weights 1 has three MSTs (any two
edges). Kruskal, scanning the edges in the order ``AB, BC, AC``, keeps ``AB, BC``; Prim from
``A`` takes ``AB`` and then, among the tied candidates ``BC`` and ``AC``, the older ``AC``.

``prim``, ``kruskal`` and ``all_minimum_spanning_trees`` (brute force, up to 7 vertices)
show it: the two trees are both members of the full list.
"""

from __future__ import annotations

import heapq
import itertools
from itertools import combinations

__all__ = [
    "all_minimum_spanning_trees",
    "kruskal",
    "prim",
]


_Edge = tuple[str, str, float]


def _find(parent: dict[str, str], x: str) -> str:
    """Return the root of ``x`` in the union-find forest ``parent``."""
    while parent[x] != x:
        x = parent[x]
    return x


def _is_acyclic(vertices: str, edges: tuple[_Edge, ...]) -> bool:
    """Return True if ``edges`` contain no cycle (so, with V - 1 edges, they span a tree)."""
    parent = {v: v for v in vertices}
    for u, v, _ in edges:
        a, b = _find(parent, u), _find(parent, v)
        if a == b:
            return False
        parent[a] = b
    return True


def kruskal(vertices: str, edges: list[_Edge]) -> frozenset[frozenset[str]]:
    """Return Kruskal's tree as a set of undirected edges (ties keep the input order).

    Examples:
        >>> triangle = [("A", "B", 1), ("B", "C", 1), ("A", "C", 1)]
        >>> sorted(map(sorted, kruskal("ABC", triangle)))
        [['A', 'B'], ['B', 'C']]
    """
    parent = {v: v for v in vertices}
    tree = set()
    for u, v, _ in sorted(edges, key=lambda e: e[2]):
        a, b = _find(parent, u), _find(parent, v)
        if a != b:
            parent[a] = b
            tree.add(frozenset((u, v)))
    return frozenset(tree)


def prim(vertices: str, edges: list[_Edge], start: str) -> frozenset[frozenset[str]]:
    """Return Prim's tree grown from ``start`` (the heap breaks ties by recency of insertion).

    Examples:
        >>> triangle = [("A", "B", 1), ("B", "C", 1), ("A", "C", 1)]
        >>> sorted(map(sorted, prim("ABC", triangle, "A")))
        [['A', 'B'], ['A', 'C']]
    """
    adjacency: dict[str, list[tuple[float, str]]] = {v: [] for v in vertices}
    for u, v, w in edges:
        adjacency[u].append((w, v))
        adjacency[v].append((w, u))
    counter = itertools.count()
    in_tree = {start}
    heap = [(w, next(counter), start, v) for w, v in adjacency[start]]
    heapq.heapify(heap)
    tree = set()
    while heap:
        _, _, u, v = heapq.heappop(heap)
        if v in in_tree:
            continue
        in_tree.add(v)
        tree.add(frozenset((u, v)))
        for w, x in adjacency[v]:
            if x not in in_tree:
                heapq.heappush(heap, (w, next(counter), v, x))
    return frozenset(tree)


def all_minimum_spanning_trees(
    vertices: str, edges: list[_Edge]
) -> set[frozenset[frozenset[str]]]:
    """Return every minimum spanning tree of a connected graph (brute force, small graphs).

    Examples:
        >>> triangle = [("A", "B", 1), ("B", "C", 1), ("A", "C", 1)]
        >>> len(all_minimum_spanning_trees("ABC", triangle))
        3
        >>> msts = all_minimum_spanning_trees("ABC", triangle)
        >>> kruskal("ABC", triangle) in msts and prim("ABC", triangle, "A") in msts
        True
        >>> kruskal("ABC", triangle) == prim("ABC", triangle, "A")    # different, same weight
        False
        >>> distinct = [("A", "B", 1), ("B", "C", 2), ("A", "C", 3)]     # distinct weights: unique
        >>> kruskal("ABC", distinct) == prim("ABC", distinct, "C")
        True
    """
    if len(vertices) > 7:
        raise ValueError("limited to 7 vertices")
    best = float("inf")
    found: set[frozenset[frozenset[str]]] = set()
    for subset in combinations(edges, len(vertices) - 1):
        if not _is_acyclic(vertices, subset):
            continue
        weight = sum(w for *_, w in subset)
        tree = frozenset(frozenset(e[:2]) for e in subset)
        if weight < best:
            best, found = weight, {tree}
        elif weight == best:
            found.add(tree)
    return found


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
