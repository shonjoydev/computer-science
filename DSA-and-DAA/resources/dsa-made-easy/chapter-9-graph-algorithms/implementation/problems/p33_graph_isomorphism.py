"""Graph isomorphism (Problem 33).

Problem
-------
Two undirected graphs ``G1`` and ``G2`` are **isomorphic** if there is a one-to-one
correspondence (bijection) ``f`` between their vertices that maps edges to edges and
non-edges to non-edges: ``{u, v}`` is an edge of ``G1`` iff ``{f(u), f(v)}`` is an edge of
``G2``. Equivalently, for *some ordering* of the vertices the adjacency matrices are equal.
Decide whether two graphs are isomorphic.

Solution
--------
No polynomial algorithm for the general problem is known (it is in NP, not known to be
NP-complete or in P; Babai's quasi-polynomial algorithm is the best result). In practice:

1. **Invariants** rule out most non-isomorphic pairs cheaply: the number of vertices, the
   number of edges, the sorted degree sequence, and a finer signature (each vertex's
   degree together with the sorted degrees of its neighbours). A mismatch proves that the
   graphs are *not* isomorphic; a match proves nothing.
2. **Backtracking** builds the bijection vertex by vertex: a vertex of ``G1`` may only be
   mapped to an unused vertex of ``G2`` with the same signature that is adjacent to the images
   of exactly the already mapped neighbours (and non-adjacent to the others). Dead ends are
   abandoned immediately. Exponential in the worst case but fast on typical graphs.

``find_isomorphism`` returns a mapping or ``None``; ``are_isomorphic`` the yes/no answer;
``brute_force_isomorphic`` tries all vertex orderings (definition: equal adjacency matrices;
for ``n <= 8``) and is used to check the other two.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Callable, Hashable, Iterable, Mapping
from itertools import permutations

__all__ = [
    "are_isomorphic",
    "brute_force_isomorphic",
    "find_isomorphism",
]


_Adjacency = dict[Hashable, set[Hashable]]


def _symmetric(graph: Mapping[Hashable, Iterable[Hashable]]) -> _Adjacency:
    adjacency: _Adjacency = {v: set() for v in graph}
    for u, neighbours in graph.items():
        for v in neighbours:
            adjacency.setdefault(v, set())
            adjacency[u].add(v)
            adjacency[v].add(u)
    return adjacency


def _signatures(adjacency: _Adjacency) -> dict[Hashable, tuple]:
    """Return each vertex's degree together with the sorted degrees of its neighbours."""
    return {
        v: (len(neighbours), tuple(sorted(len(adjacency[x]) for x in neighbours)))
        for v, neighbours in adjacency.items()
    }


def _priority_key(adjacency: _Adjacency) -> Callable[[Hashable], tuple]:
    """Sort key putting the highest-degree vertices first (ties broken by ``repr``)."""
    return lambda v: (-len(adjacency[v]), repr(v))


def _component_order(
    adjacency: _Adjacency, start: Hashable, placed: set[Hashable]
) -> list[Hashable]:
    """BFS order of the component of ``start``, visiting high-degree neighbours first."""
    key = _priority_key(adjacency)
    order: list[Hashable] = []
    queue = deque([start])
    placed.add(start)
    while queue:
        u = queue.popleft()
        order.append(u)
        for x in sorted(adjacency[u], key=key):
            if x not in placed:
                placed.add(x)
                queue.append(x)
    return order


def _matching_order(adjacency: _Adjacency) -> list[Hashable]:
    """Order the vertices most-constrained first, keeping the mapped part connected."""
    order: list[Hashable] = []
    placed: set[Hashable] = set()
    for start in sorted(adjacency, key=_priority_key(adjacency)):
        if start not in placed:
            order.extend(_component_order(adjacency, start, placed))
    return order


class _Search:
    """Backtracking search for a bijection from the vertices of ``a`` to those of ``b``."""

    def __init__(self, a: _Adjacency, b: _Adjacency) -> None:
        self.a, self.b = a, b
        self.sig_a, self.sig_b = _signatures(a), _signatures(b)
        self.order = _matching_order(a)
        self.mapping: dict[Hashable, Hashable] = {}
        self.used: set[Hashable] = set()

    def signatures_match(self) -> bool:
        """Return False if the sorted signature multisets differ (not isomorphic)."""
        return sorted(self.sig_a.values()) == sorted(self.sig_b.values())

    def run(self) -> bool:
        """Try to complete the mapping; on success it is left in ``self.mapping``."""
        return self._extend(0)

    def _extend(self, i: int) -> bool:
        if i == len(self.order):
            return True
        u = self.order[i]
        for candidate in self.b:
            if not self._can_map(u, candidate):
                continue
            self.mapping[u] = candidate
            self.used.add(candidate)
            if self._extend(i + 1):
                return True
            del self.mapping[u]
            self.used.discard(candidate)
        return False

    def _can_map(self, u: Hashable, candidate: Hashable) -> bool:
        """``candidate`` is unused, has ``u``'s signature, and mirrors ``u``'s adjacencies."""
        if candidate in self.used or self.sig_b[candidate] != self.sig_a[u]:
            return False
        return all(
            (x in self.a[u]) == (self.mapping[x] in self.b[candidate]) for x in self.mapping
        )


def find_isomorphism(
    g1: Mapping[Hashable, Iterable[Hashable]], g2: Mapping[Hashable, Iterable[Hashable]]
) -> dict[Hashable, Hashable] | None:
    """Return a bijection ``V1 -> V2`` preserving adjacency, or None if the graphs differ.

    Examples:
        >>> square = {1: [2, 4], 2: [1, 3], 3: [2, 4], 4: [3, 1]}
        >>> relabelled = {"a": ["c", "d"], "b": ["c", "d"], "c": ["a", "b"], "d": ["a", "b"]}
        >>> mapping = find_isomorphism(square, relabelled)
        >>> all((mapping[v] in relabelled[mapping[u]]) for u in square for v in square[u])
        True
        >>> path = {1: [2], 2: [1, 3], 3: [2], 4: []}
        >>> star = {"c": ["x", "y", "z"], "x": [], "y": [], "z": []}
        >>> find_isomorphism(path, star) is None           # same sizes, different degrees
        True
    """
    a, b = _symmetric(g1), _symmetric(g2)
    if len(a) != len(b) or sum(map(len, a.values())) != sum(map(len, b.values())):
        return None
    search = _Search(a, b)
    if not search.signatures_match() or not search.run():
        return None
    return dict(search.mapping)


def are_isomorphic(
    g1: Mapping[Hashable, Iterable[Hashable]], g2: Mapping[Hashable, Iterable[Hashable]]
) -> bool:
    """Return True if the two undirected graphs are isomorphic.

    Examples:
        >>> triangle_plus_tail = {1: [2, 3], 2: [1, 3], 3: [1, 2, 4], 4: [3]}
        >>> are_isomorphic(triangle_plus_tail, {"p": ["q", "r", "s"], "q": ["p", "r"],
        ...                                      "r": ["p", "q"], "s": ["p"]})
        True
        >>> cycle6 = {i: [(i - 1) % 6, (i + 1) % 6] for i in range(6)}
        >>> two_triangles = {0: [1, 2], 1: [0, 2], 2: [0, 1], 3: [4, 5], 4: [3, 5], 5: [3, 4]}
        >>> are_isomorphic(cycle6, two_triangles)           # same degrees, not isomorphic
        False
    """
    return find_isomorphism(g1, g2) is not None


def brute_force_isomorphic(
    g1: Mapping[Hashable, Iterable[Hashable]], g2: Mapping[Hashable, Iterable[Hashable]]
) -> bool:
    """Decide isomorphism from the definition: do some orderings give equal adjacency matrices?

    Examples:
        >>> brute_force_isomorphic({1: [2], 2: [1], 3: []}, {"a": [], "b": ["c"], "c": ["b"]})
        True
    """
    a, b = _symmetric(g1), _symmetric(g2)
    if len(a) != len(b):
        return False
    if len(a) > 8:
        raise ValueError("limited to 8 vertices")
    first = list(a)
    matrix_a = [[int(y in a[x]) for y in first] for x in first]
    for order in permutations(b):
        if all(
            matrix_a[i][j] == int(order[j] in b[order[i]])
            for i in range(len(first))
            for j in range(len(first))
        ):
            return True
    return False


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
