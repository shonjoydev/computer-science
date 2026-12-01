"""Maximum-weight spanning tree (Problem 9).

Problem
-------
Give an algorithm for finding the maximum-weight spanning tree of a graph.

Solution
--------
The greedy proofs of Kruskal's and Prim's algorithms use only the *comparison* of edge
weights, so reversing the comparison gives the maximum spanning tree: sort the edges by
**decreasing** weight (Kruskal) or, equivalently, **negate every weight** and compute an
ordinary minimum spanning tree. The same tree results: ``max = -min(-w)``. O(E log E).

``maximum_spanning_tree`` runs Kruskal with the order reversed (a disjoint-sets
structure rejects edges that would close a cycle); a disconnected graph gives a
maximum spanning forest.
"""

from __future__ import annotations

from collections.abc import Hashable, Iterable
from typing import TypeVar

__all__ = [
    "maximum_spanning_tree",
]


V = TypeVar("V", bound=Hashable)


def maximum_spanning_tree(
    vertices: Iterable[V], edges: Iterable[tuple[V, V, float]], largest: bool = True
) -> list[tuple[V, V, float]]:
    """Return the edges of a maximum-weight spanning forest (``largest=False``: minimum).

    Examples:
        >>> edges = [("A", "B", 4), ("B", "C", 8), ("A", "C", 2), ("C", "D", 7), ("B", "D", 1)]
        >>> tree = maximum_spanning_tree("ABCD", edges)
        >>> tree, sum(w for _, _, w in tree)
        ([('B', 'C', 8), ('C', 'D', 7), ('A', 'B', 4)], 19)
        >>> negated = [(u, v, -w) for u, v, w in edges]        # the minimum tree of -w is the same
        >>> minimum_of_negated = maximum_spanning_tree("ABCD", negated, largest=False)
        >>> {frozenset(e[:2]) for e in minimum_of_negated} == {frozenset(e[:2]) for e in tree}
        True
    """
    parent: dict[V, V] = {v: v for v in vertices}

    def find(x: V) -> V:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    tree = []
    for u, v, w in sorted(edges, key=lambda e: e[2], reverse=largest):
        a, b = find(u), find(v)
        if a != b:
            parent[a] = b
            tree.append((u, v, w))
    return tree


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
