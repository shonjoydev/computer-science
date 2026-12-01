"""Lowest common ancestor in a DAG (Problem 31).

Problem
-------
Find the lowest common ancestor (LCA) of two vertices ``v`` and ``w`` in a directed acyclic
graph. An edge ``u -> x`` means ``u`` is a parent of ``x``; the ancestors of ``x`` are all
vertices with a directed path to ``x`` (including ``x`` itself).

Solution
--------
In a DAG a vertex can have several parents, so the set of common ancestors is not a chain
and there can be **several** "lowest" ones (``a`` and ``b`` below are both parents of ``x`` and
``y``). The chapter's rule picks one: define the **height** of a vertex as the length of the
longest path from a root to it; the common ancestor of maximum height is an LCA.

Why this is a real LCA: if some other common ancestor ``z`` were a *descendant* of that vertex
``u``, then ``z`` would have a longer path from a root than ``u`` (the path to ``u`` plus the
edges down to ``z``), contradicting maximality. Hence no common ancestor lies below ``u``.
Ties between vertices of equal height are broken by the vertex order.

``lca_by_height``
    The chapter's rule. O(V + E): heights by one topological pass, ancestors by a
    reverse search.
``lowest_common_ancestors``
    *All* lowest common ancestors: the common ancestors that have no other common
    ancestor as a descendant.

Both return ``None`` / the empty set when there is no common ancestor.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

__all__ = [
    "heights",
    "lca_by_height",
    "lowest_common_ancestors",
]


V = TypeVar("V", bound=Hashable)


def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def heights(graph: Mapping[V, Iterable[V]]) -> dict[V, int]:
    """Return the length of the longest path from any root to each vertex.

    Raises:
        ValueError: If the graph has a cycle.

    Examples:
        >>> heights({"r": ["a", "b"], "a": ["x"], "b": ["x"], "x": []})
        {'r': 0, 'a': 1, 'b': 1, 'x': 2}
    """
    nodes = _vertices(graph)
    indegree = dict.fromkeys(nodes, 0)
    for successors in graph.values():
        for v in successors:
            indegree[v] += 1
    height = dict.fromkeys(nodes, 0)
    queue = deque(v for v in nodes if indegree[v] == 0)
    done = 0
    while queue:
        u = queue.popleft()
        done += 1
        for v in graph.get(u, ()):
            height[v] = max(height[v], height[u] + 1)
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    if done != len(nodes):
        raise ValueError("the graph has a directed cycle")
    return height


def _ancestors(parents: Mapping[V, list[V]], x: V) -> set[V]:
    found = {x}
    stack = [x]
    while stack:
        u = stack.pop()
        for p in parents.get(u, ()):
            if p not in found:
                found.add(p)
                stack.append(p)
    return found


def _parents(graph: Mapping[V, Iterable[V]]) -> dict[V, list[V]]:
    parents: dict[V, list[V]] = {}
    for u, successors in graph.items():
        for v in successors:
            parents.setdefault(v, []).append(u)
    return parents


def lca_by_height(graph: Mapping[V, Iterable[V]], v: V, w: V) -> V | None:
    """Return the common ancestor of maximum height, or None if there is none.

    Examples:
        >>> dag = {"r": ["a", "b"], "a": ["x", "y"], "b": ["x", "y"], "x": [], "y": []}
        >>> lca_by_height(dag, "x", "y")           # a and b tie: the first in vertex order
        'a'
        >>> tree = {"r": ["a", "b"], "a": ["x"], "b": ["y"], "x": [], "y": []}
        >>> lca_by_height(tree, "x", "y"), lca_by_height(tree, "x", "a")
        ('r', 'a')
        >>> lca_by_height({"p": ["x"], "q": ["y"], "x": [], "y": []}, "x", "y") is None
        True
    """
    parents = _parents(graph)
    common = _ancestors(parents, v) & _ancestors(parents, w)
    if not common:
        return None
    height = heights(graph)
    order = {u: i for i, u in enumerate(_vertices(graph))}
    return max(common, key=lambda u: (height[u], -order[u]))


def lowest_common_ancestors(graph: Mapping[V, Iterable[V]], v: V, w: V) -> set[V]:
    """Return every common ancestor that has no other common ancestor below it.

    Examples:
        >>> dag = {"r": ["a", "b"], "a": ["x", "y"], "b": ["x", "y"], "x": [], "y": []}
        >>> sorted(lowest_common_ancestors(dag, "x", "y"))
        ['a', 'b']
    """
    parents = _parents(graph)
    common = _ancestors(parents, v) & _ancestors(parents, w)
    below = set()  # common ancestors that are proper ancestors of another common ancestor
    for u in common:
        below |= _ancestors(parents, u) - {u}
    return common - below


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
