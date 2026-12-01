"""Shortest ancestral path (Problem 32).

Problem
-------
In a DAG (edge ``u -> x``: ``u`` is a parent of ``x``) an **ancestral path** between ``v``
and ``w`` goes from ``v`` up to a common ancestor ``x`` and down to ``w``; its length is the
number of edges. Find a shortest one and the common ancestor ``x`` it uses.

Solution
--------
Run BFS **backwards** (along reversed edges, i.e. towards ancestors) from ``v`` and from
``w``: this gives ``dist_v[x]`` and ``dist_w[x]``, the shortest distance from ``x`` down to
each of them, for every common ancestor ``x``. The shortest ancestral path uses the common
ancestor that minimises ``dist_v[x] + dist_w[x]``. Two BFS passes plus one scan:
**O(V + E)**. The shortest ancestral path is generally *not* through the lowest common
ancestor of the chapter's height rule.

``shortest_ancestral_path`` returns ``(length, ancestor, path)`` with ``path`` listing the
vertices from ``v`` up to the ancestor and down to ``w``, or ``None`` if there is no
common ancestor.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

__all__ = [
    "shortest_ancestral_path",
]


V = TypeVar("V", bound=Hashable)


def _ancestor_bfs(parents: Mapping[V, list[V]], start: V) -> tuple[dict[V, int], dict[V, V]]:
    """Distances from every ancestor down to ``start`` and the child each was reached from."""
    dist = {start: 0}
    toward: dict[V, V] = {}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for p in parents.get(u, ()):
            if p not in dist:
                dist[p] = dist[u] + 1
                toward[p] = u
                queue.append(p)
    return dist, toward


def shortest_ancestral_path(
    graph: Mapping[V, Iterable[V]], v: V, w: V
) -> tuple[int, V, list[V]] | None:
    """Return ``(length, common ancestor, path from v up and down to w)`` or None.

    Examples:
        >>> dag = {"r": ["a", "b"], "a": ["c"], "c": ["v"], "b": ["w"], "r2": ["v", "w"],
        ...        "v": [], "w": []}
        >>> shortest_ancestral_path(dag, "v", "w")       # via r2: 2 edges (r through a, c: 5)
        (2, 'r2', ['v', 'r2', 'w'])
        >>> shortest_ancestral_path(dag, "v", "v")
        (0, 'v', ['v'])
        >>> shortest_ancestral_path({"p": ["x"], "q": ["y"], "x": [], "y": []}, "x", "y") is None
        True
    """
    parents: dict[V, list[V]] = {}
    for u, successors in graph.items():
        for x in successors:
            parents.setdefault(x, []).append(u)
    dist_v, toward_v = _ancestor_bfs(parents, v)
    dist_w, toward_w = _ancestor_bfs(parents, w)
    common = [x for x in dist_v if x in dist_w]
    if not common:
        return None
    best = min(common, key=lambda x: dist_v[x] + dist_w[x])
    up = [best]
    while up[-1] != v:
        up.append(toward_v[up[-1]])
    down = [best]
    while down[-1] != w:
        down.append(toward_w[down[-1]])
    return dist_v[best] + dist_w[best], best, up[::-1] + down[1:]


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
