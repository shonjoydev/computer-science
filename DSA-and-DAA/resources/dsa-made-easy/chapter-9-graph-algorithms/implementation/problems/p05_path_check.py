"""Path check: disjoint sets or DFS? (Problem 5).

Problem
-------
To check whether there is a path from a source ``s`` to a target ``t``, which is better:
disjoint sets or DFS?

Solution
--------
It depends on *how often* you ask and whether the graph *changes*.

* **One query on a fixed graph**: DFS (or BFS), O(V + E). Building a union-find first
  costs O(E * alpha(V)) and answers nothing more, so it is no better.
* **Many queries, or edges that keep being added** (an undirected graph): disjoint sets.
  Each new edge is one ``union`` and each query two ``find`` operations, so almost
  O(1) each (amortised O(alpha(V))), while DFS would restart for every query,
  O(V + E) each.
* **Directed graphs**: union-find only knows *connectivity*, which is symmetric, so it
  cannot answer "is there a path from s to t?" (it ignores the direction); use a search.
* Edge **deletions** are not supported by union-find.

``has_path_dfs`` and ``PathQueries`` implement the two strategies for undirected graphs.
"""

from __future__ import annotations

from collections.abc import Hashable, Iterable, Mapping
from typing import Generic, TypeVar

__all__ = [
    "PathQueries",
    "has_path_dfs",
]


V = TypeVar("V", bound=Hashable)


def has_path_dfs(graph: Mapping[V, Iterable[V]], s: V, t: V) -> bool:
    """Return True if ``t`` is reachable from ``s`` (iterative DFS, O(V + E)).

    Examples:
        >>> g = {1: [2], 2: [1, 3], 3: [2], 4: []}
        >>> has_path_dfs(g, 1, 3), has_path_dfs(g, 1, 4), has_path_dfs(g, 4, 4)
        (True, False, True)
    """
    seen = {s}
    stack = [s]
    while stack:
        u = stack.pop()
        if u == t:
            return True
        for v in graph.get(u, ()):
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return False


class PathQueries(Generic[V]):
    """Connectivity of an *undirected* graph that grows edge by edge (union-find inside).

    Examples:
        >>> paths = PathQueries(range(5))
        >>> paths.add_edge(0, 1); paths.add_edge(3, 4)
        >>> paths.has_path(0, 1), paths.has_path(1, 3)
        (True, False)
        >>> paths.add_edge(1, 3)                  # a new edge: one union, no re-search
        >>> paths.has_path(0, 4)
        True
    """

    def __init__(self, vertices: Iterable[V]) -> None:
        self._parent: dict[V, V] = {v: v for v in vertices}
        self._size = dict.fromkeys(self._parent, 1)

    def _find(self, x: V) -> V:
        while self._parent[x] != x:
            self._parent[x] = self._parent[self._parent[x]]
            x = self._parent[x]
        return x

    def add_edge(self, u: V, v: V) -> None:
        """Record the undirected edge ``{u, v}``."""
        a, b = self._find(u), self._find(v)
        if a != b:
            if self._size[a] < self._size[b]:
                a, b = b, a
            self._parent[b] = a
            self._size[a] += self._size[b]

    def has_path(self, s: V, t: V) -> bool:
        """Return True if ``s`` and ``t`` are connected."""
        return self._find(s) == self._find(t)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
