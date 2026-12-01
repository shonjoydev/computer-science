"""Count the connected components of an undirected graph (Problems 19 and 20).

Problem
-------
Count the connected components of an undirected graph using (Problem 19) DFS and
(Problem 20) BFS.

Solution
--------
A search from a vertex visits exactly its component. So scan the vertices; whenever one
is still unvisited, start a new search from it, mark its whole component visited and
add one to the counter. Every vertex and edge is handled once: **O(V + E)** with adjacency
lists. DFS and BFS differ only in the container (stack or queue). Both are iterative here.
The graph must list every edge in both directions.

``component_labels`` returns the component number of every vertex, which also answers
"are ``u`` and ``v`` connected?".
"""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

__all__ = [
    "component_labels",
    "count_components_bfs",
    "count_components_dfs",
]


V = TypeVar("V", bound=Hashable)


def _vertices(graph: Mapping[V, Iterable[V]]) -> list[V]:
    seen: dict[V, None] = dict.fromkeys(graph)
    for neighbours in graph.values():
        for v in neighbours:
            seen.setdefault(v)
    return list(seen)


def count_components_dfs(graph: Mapping[V, Iterable[V]]) -> int:
    """Count the connected components using DFS (an explicit stack).

    Examples:
        >>> g = {1: [2], 2: [1, 3], 3: [2], 4: [5], 5: [4], 6: []}
        >>> count_components_dfs(g), count_components_dfs({})
        (3, 0)
    """
    seen: set[V] = set()
    count = 0
    for root in _vertices(graph):
        if root in seen:
            continue
        count += 1
        seen.add(root)
        stack = [root]
        while stack:
            u = stack.pop()
            for v in graph.get(u, ()):
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
    return count


def count_components_bfs(graph: Mapping[V, Iterable[V]]) -> int:
    """Count the connected components using BFS (a queue).

    Examples:
        >>> g = {1: [2], 2: [1, 3], 3: [2], 4: [5], 5: [4], 6: []}
        >>> count_components_bfs(g)
        3
    """
    seen: set[V] = set()
    count = 0
    for root in _vertices(graph):
        if root in seen:
            continue
        count += 1
        seen.add(root)
        queue = deque([root])
        while queue:
            u = queue.popleft()
            for v in graph.get(u, ()):
                if v not in seen:
                    seen.add(v)
                    queue.append(v)
    return count


def component_labels(graph: Mapping[V, Iterable[V]]) -> dict[V, int]:
    """Return ``{vertex: component number}`` (numbers start at 0).

    Examples:
        >>> g = {1: [2], 2: [1], 3: []}
        >>> component_labels(g)
        {1: 0, 2: 0, 3: 1}
    """
    label: dict[V, int] = {}
    for root in _vertices(graph):
        if root in label:
            continue
        number = len(set(label.values()))
        label[root] = number
        stack = [root]
        while stack:
            u = stack.pop()
            for v in graph.get(u, ()):
                if v not in label:
                    label[v] = number
                    stack.append(v)
    return label


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
