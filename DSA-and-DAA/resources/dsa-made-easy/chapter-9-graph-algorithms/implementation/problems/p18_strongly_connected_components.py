"""Strongly connected components (Problem 18).

Problem
-------
In a directed graph two vertices ``u`` and ``v`` are **strongly connected** if there is a
path from ``u`` to ``v`` *and* a path from ``v`` to ``u``. This is an equivalence
relation; its classes are the **strongly connected components (SCCs)**. Find them.

For the chapter's graph (``A -> B -> C -> A``, ``A -> D``, ``C -> D``) the components are
``{A, B, C}`` and ``{D}``.

Solutions
---------
``kosaraju_scc`` (two DFS passes, O(V + E))
    1. Run DFS on ``G`` and record the vertices in order of **finishing**.
    2. Run DFS on the **reverse graph** ``G^R`` (every edge flipped), starting the searches
       in *decreasing* finishing order. Each search tree is exactly one SCC: the first
       finishing vertex of ``G`` lies in a *source* component of the condensation, which in
       ``G^R`` can reach nothing but itself.
    The components come out in topological order of the condensation (sources first).
``tarjan_scc`` (one DFS pass, O(V + E))
    Keep a stack of open vertices and the usual ``index`` / ``lowlink`` numbers; when a
    vertex finishes with ``lowlink == index`` it is the root of a component, and the
    vertices above it on the stack form that component. Components come out in
    *reverse* topological order.
``condensation``
    Contracts every SCC to a vertex: the result is always a DAG.

Both searches are iterative (no recursion limit).
"""

# cspell:ignore kosaraju tarjan

from __future__ import annotations

from collections.abc import Hashable, Iterable, Iterator, Mapping
from typing import TypeVar

__all__ = [
    "condensation",
    "kosaraju_scc",
    "tarjan_scc",
]


V = TypeVar("V", bound=Hashable)


def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for successors in graph.values():
        for v in successors:
            seen.setdefault(v)
    return list(seen)


def _finish_from(graph: Mapping[V, Iterable[V]], root: V, seen: set[V], finished: list[V]) -> None:
    """Iterative DFS from ``root``; append each vertex to ``finished`` as it completes."""
    seen.add(root)
    stack = [(root, iter(graph.get(root, ())))]
    while stack:
        u, successors = stack[-1]
        for v in successors:
            if v not in seen:
                seen.add(v)
                stack.append((v, iter(graph.get(v, ()))))
                break
        else:
            finished.append(u)
            stack.pop()


def _finishing_order(graph: Mapping[V, Iterable[V]], nodes: list[V]) -> list[V]:
    """Pass 1 of Kosaraju: the vertices of ``graph`` in order of DFS finishing time."""
    finished: list[V] = []
    seen: set[V] = set()
    for root in nodes:
        if root not in seen:
            _finish_from(graph, root, seen, finished)
    return finished


def _reverse_graph(graph: Mapping[V, Iterable[V]], nodes: list[V]) -> dict[V, list[V]]:
    """Return ``G^R``: every edge ``u -> v`` flipped to ``v -> u``."""
    reverse: dict[V, list[V]] = {v: [] for v in nodes}
    for u, successors in graph.items():
        for v in successors:
            reverse[v].append(u)
    return reverse


def _collect_component(reverse: Mapping[V, list[V]], root: V, assigned: set[V]) -> list[V]:
    """Pass 2 of Kosaraju: gather everything reachable from ``root`` in ``G^R`` and unassigned."""
    assigned.add(root)
    component = [root]
    stack = [root]
    while stack:
        u = stack.pop()
        for v in reverse[u]:
            if v not in assigned:
                assigned.add(v)
                component.append(v)
                stack.append(v)
    return component


def kosaraju_scc(graph: Mapping[V, Iterable[V]]) -> list[list[V]]:
    """Return the strongly connected components (Kosaraju's two-pass algorithm).

    Examples:
        >>> g = {"A": ["B", "D"], "B": ["C"], "C": ["A", "D"], "D": []}
        >>> kosaraju_scc(g)
        [['A', 'C', 'B'], ['D']]
        >>> sorted(map(sorted, kosaraju_scc({1: [2], 2: [3], 3: [1], 4: [3]})))
        [[1, 2, 3], [4]]
    """
    nodes = _vertices(graph)
    finished = _finishing_order(graph, nodes)
    reverse = _reverse_graph(graph, nodes)
    components: list[list[V]] = []
    assigned: set[V] = set()
    for root in reversed(finished):  # DFS on G^R in decreasing finishing order
        if root not in assigned:
            components.append(_collect_component(reverse, root, assigned))
    return components


class _Tarjan:
    """State of one run of Tarjan's algorithm: DFS numbers, low-links and the open stack."""

    def __init__(self, graph: Mapping[V, Iterable[V]]) -> None:
        self.graph = graph
        self.index: dict[V, int] = {}
        self.low: dict[V, int] = {}
        self.on_stack: set[V] = set()
        self.open_vertices: list[V] = []
        self.components: list[list[V]] = []

    def run(self) -> list[list[V]]:
        for root in _vertices(self.graph):
            if root not in self.index:
                self._explore(root)
        return self.components

    def _discover(self, v: V) -> tuple[V, Iterator[V]]:
        self.index[v] = self.low[v] = len(self.index)  # DFS numbers count 0, 1, 2, ...
        self.open_vertices.append(v)
        self.on_stack.add(v)
        return v, iter(self.graph.get(v, ()))

    def _explore(self, root: V) -> None:
        work = [self._discover(root)]
        while work:
            self._step(work)

    def _step(self, work: list[tuple[V, Iterator[V]]]) -> None:
        """Advance the top vertex: descend to an undiscovered successor, or finish it."""
        u, successors = work[-1]
        for v in successors:
            if v not in self.index:
                work.append(self._discover(v))
                return
            if v in self.on_stack:
                self.low[u] = min(self.low[u], self.index[v])
        work.pop()
        if work:
            parent = work[-1][0]
            self.low[parent] = min(self.low[parent], self.low[u])
        if self.low[u] == self.index[u]:  # u is the root of a component
            self.components.append(self._pop_component(u))

    def _pop_component(self, root: V) -> list[V]:
        """Pop the open stack down to and including ``root``: that is one component."""
        component = []
        while True:
            w = self.open_vertices.pop()
            self.on_stack.discard(w)
            component.append(w)
            if w == root:
                return component


def tarjan_scc(graph: Mapping[V, Iterable[V]]) -> list[list[V]]:
    """Return the strongly connected components (Tarjan's single-pass algorithm).

    Examples:
        >>> g = {"A": ["B", "D"], "B": ["C"], "C": ["A", "D"], "D": []}
        >>> tarjan_scc(g)
        [['D'], ['C', 'B', 'A']]
    """
    return _Tarjan(graph).run()


def condensation(graph: Mapping[V, Iterable[V]], components: list[list[V]]) -> dict[int, set[int]]:
    """Return the component DAG: ``{component index: {indices of successor components}}``.

    Examples:
        >>> g = {"A": ["B", "D"], "B": ["C"], "C": ["A", "D"], "D": []}
        >>> parts = kosaraju_scc(g)
        >>> condensation(g, parts)
        {0: {1}, 1: set()}
    """
    where = {v: i for i, component in enumerate(components) for v in component}
    dag: dict[int, set[int]] = {i: set() for i in range(len(components))}
    for u, successors in graph.items():
        for v in successors:
            if where[u] != where[v]:
                dag[where[u]].add(where[v])
    return dag


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
