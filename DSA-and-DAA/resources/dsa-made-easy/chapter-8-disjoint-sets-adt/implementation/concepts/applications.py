"""Applications of disjoint sets (Section 8.4).

Problem
-------
The structure is rarely the goal; it is the engine inside other algorithms:

* **Kruskal's minimum spanning tree**: take edges by increasing weight and keep an
  edge only if its ends are in different components (otherwise it closes a cycle).
* **Cycle detection** in an undirected graph: the first edge whose ends are already
  connected closes a cycle.
* **Connected components of an image** (or any grid): union neighbouring set
  pixels, then count the sets.
* **Tarjan's offline least common ancestor**: answer many LCA queries in one DFS.
* **Equivalence of finite automata** (Hopcroft-Karp): two start states are
  equivalent when no word separates them; merge states that must be equivalent.

Solutions
---------
All of them use the same few lines: ``make_set``, ``find`` (path halving) and
``union`` by size, kept in the small ``_DisjointSets`` helper (the full class is
``disjoint_sets.py``). Costs are O(m alpha(n)) for the union-find part.

``kruskal_mst``              O(E log E) (the sort dominates)
``has_cycle``                O(E alpha(V))
``label_components``         O(R * C alpha(R * C))
``offline_lca``              O((V + Q) alpha(V))
``dfa_equivalent``           O(|alphabet| * (n1 + n2) alpha(n1 + n2))
"""

from __future__ import annotations

from collections.abc import Hashable, Iterable, Mapping, Sequence
from typing import Any, Generic, NamedTuple, TypeVar

__all__ = [
    "Dfa",
    "dfa_equivalent",
    "has_cycle",
    "kruskal_mst",
    "label_components",
    "offline_lca",
]


T = TypeVar("T", bound=Hashable)


class _DisjointSets(Generic[T]):
    """A minimal union-find (union by size, path halving) used by the algorithms below."""

    def __init__(self, elements: Iterable[T] = ()) -> None:
        self._parent: dict[T, T] = {}
        self._size: dict[T, int] = {}
        for element in elements:
            self.make_set(element)

    def make_set(self, x: T) -> None:
        if x not in self._parent:
            self._parent[x] = x
            self._size[x] = 1

    def find(self, x: T) -> T:
        parent = self._parent
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(self, x: T, y: T) -> bool:
        a, b = self.find(x), self.find(y)
        if a == b:
            return False
        if self._size[a] < self._size[b]:
            a, b = b, a
        self._parent[b] = a
        self._size[a] += self._size.pop(b)
        return True


def kruskal_mst(
    n: int, edges: Iterable[tuple[float, int, int]]
) -> tuple[float, list[tuple[float, int, int]]]:
    """Return ``(total weight, chosen edges)`` of a minimum spanning forest.

    ``edges`` are ``(weight, u, v)`` triples over the vertices ``0 .. n - 1``. A graph
    that is not connected yields a spanning *forest*.

    Examples:
        >>> edges = [(7, 0, 1), (5, 0, 3), (8, 1, 2), (9, 1, 3), (7, 1, 4),
        ...          (5, 2, 4), (15, 3, 4), (6, 3, 5), (8, 4, 5), (9, 4, 6), (11, 5, 6)]
        >>> total, chosen = kruskal_mst(7, edges)
        >>> total, len(chosen)
        (39, 6)
        >>> kruskal_mst(4, [(1, 0, 1), (2, 2, 3)])[0]     # two components
        3
    """
    sets = _DisjointSets(range(n))
    total: float = 0
    chosen: list[tuple[float, int, int]] = []
    for weight, u, v in sorted(edges):
        if sets.union(u, v):
            total += weight
            chosen.append((weight, u, v))
    return total, chosen


def has_cycle(n: int, edges: Iterable[tuple[int, int]]) -> bool:
    """Return True if the undirected graph on ``0 .. n - 1`` contains a cycle.

    Examples:
        >>> has_cycle(4, [(0, 1), (1, 2), (2, 3)])
        False
        >>> has_cycle(4, [(0, 1), (1, 2), (2, 0)])
        True
        >>> has_cycle(2, [(0, 1), (1, 0)])        # a repeated edge is a cycle of length 2
        True
    """
    sets = _DisjointSets(range(n))
    return any(not sets.union(u, v) for u, v in edges)


def label_components(grid: Sequence[Sequence[int]]) -> tuple[int, list[list[int]]]:
    """Label the 4-connected regions of 1-cells; return ``(count, labels)``.

    Cells equal to 0 get label 0; regions are numbered 1, 2, ... in row-major order of
    their first cell.

    Examples:
        >>> image = [[1, 1, 0, 0],
        ...          [0, 1, 0, 1],
        ...          [1, 0, 0, 1],
        ...          [1, 0, 1, 1]]
        >>> count, labels = label_components(image)
        >>> count
        3
        >>> labels
        [[1, 1, 0, 0], [0, 1, 0, 2], [3, 0, 0, 2], [3, 0, 2, 2]]
        >>> label_components([])
        (0, [])
    """
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    sets = _DisjointSets(r * cols + c for r in range(rows) for c in range(cols) if grid[r][c])
    for r in range(rows):
        for c in range(cols):
            if grid[r][c]:
                if r > 0 and grid[r - 1][c]:
                    sets.union(r * cols + c, (r - 1) * cols + c)
                if c > 0 and grid[r][c - 1]:
                    sets.union(r * cols + c, r * cols + c - 1)
    names: dict[int, int] = {}
    labels = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if grid[r][c]:
                root = sets.find(r * cols + c)
                labels[r][c] = names.setdefault(root, len(names) + 1)
    return len(names), labels


def offline_lca(
    children: Mapping[T, Sequence[T]], root: T, queries: Iterable[tuple[T, T]]
) -> dict[tuple[T, T], T]:
    """Return the lowest common ancestor of every queried pair (Tarjan's offline algorithm).

    One depth-first traversal visits the tree. When a node's subtree is finished its set
    is merged into its parent's set and the set's *ancestor* label is moved to the parent.
    For a query ``(u, v)``, the moment the second node of the pair is finished, the first
    one is already visited and ``ancestor[find(first)]`` is their LCA. The traversal is
    iterative, so deep trees are safe.

    Examples:
        >>> tree = {1: [2, 3], 2: [4, 5], 3: [6], 5: [7, 8]}
        >>> offline_lca(tree, 1, [(4, 8), (7, 8), (6, 4), (5, 5), (3, 6)])
        {(4, 8): 2, (7, 8): 5, (6, 4): 1, (5, 5): 5, (3, 6): 3}
    """
    wanted: dict[T, list[T]] = {}
    pairs = list(queries)
    for u, v in pairs:
        wanted.setdefault(u, []).append(v)
        wanted.setdefault(v, []).append(u)
    sets = _DisjointSets([root])
    ancestor: dict[T, T] = {root: root}
    visited: set[T] = set()
    answers: dict[tuple[T, T], T] = {}
    stack = [(root, iter(children.get(root, ())))]
    while stack:
        node, remaining = stack[-1]
        child = next(remaining, None)
        if child is not None:
            sets.make_set(child)
            ancestor[child] = child
            stack.append((child, iter(children.get(child, ()))))
            continue
        stack.pop()
        visited.add(node)
        for other in wanted.get(node, ()):
            if other in visited:
                answers[(node, other)] = ancestor[sets.find(other)]
        if stack:
            parent = stack[-1][0]
            sets.union(parent, node)
            ancestor[sets.find(parent)] = parent
    result: dict[tuple[T, T], T] = {}
    for u, v in pairs:
        result[(u, v)] = answers[(u, v)] if (u, v) in answers else answers[(v, u)]
    return result


class Dfa(NamedTuple):
    """A complete deterministic finite automaton: ``delta[(state, symbol)]`` is the next state."""

    start: Any
    accepting: frozenset
    delta: Mapping[tuple[Any, str], Any]


def dfa_equivalent(a: Dfa, b: Dfa, alphabet: Iterable[str]) -> bool:
    """Return True if the two DFAs accept exactly the same language (Hopcroft-Karp).

    Start with the two start states in one set. For every pair of states that must be
    equivalent, check that they agree on acceptance and that, for each symbol, their
    successors are equivalent too; successors are merged (and queued) only if they were
    not already in one set. Every merge reduces the number of sets, so at most
    ``n1 + n2 - 1`` pairs are ever processed.

    Examples:
        >>> even_a = Dfa(0, frozenset({0}), {(0, "a"): 1, (1, "a"): 0})   # even number of a's
        >>> redundant = Dfa("p", frozenset({"p", "r"}),   # same language with a redundant state
        ...                 {("p", "a"): "q", ("q", "a"): "r", ("r", "a"): "q"})
        >>> dfa_equivalent(even_a, redundant, "a")
        True
        >>> mod3 = Dfa(0, frozenset({0}), {(0, "a"): 1, (1, "a"): 2, (2, "a"): 0})
        >>> dfa_equivalent(even_a, mod3, "a")             # differs on "aa"
        False
    """
    symbols = list(alphabet)
    sets: _DisjointSets[tuple[str, Any]] = _DisjointSets()
    first, second = ("A", a.start), ("B", b.start)
    sets.make_set(first)
    sets.make_set(second)
    sets.union(first, second)
    pending = [(a.start, b.start)]
    while pending:
        p, q = pending.pop()
        if (p in a.accepting) != (q in b.accepting):
            return False
        for symbol in symbols:
            p2, q2 = a.delta[(p, symbol)], b.delta[(q, symbol)]
            x, y = ("A", p2), ("B", q2)
            sets.make_set(x)
            sets.make_set(y)
            if sets.union(x, y):
                pending.append((p2, q2))
    return True


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
