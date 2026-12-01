"""Does DFS find the shortest path? (Problem 53).

Problem
-------
Does a Depth First Search from ``s`` find the shortest path to ``w`` in an unweighted graph?

Solution
--------
**No.** DFS follows one branch as deep as it can and reports the *first* path to ``w`` it
stumbles on, which may be long and winding while a direct edge sits in a branch it has not
tried yet. **BFS** explores by increasing distance, so the first time it reaches ``w`` it has
used the fewest possible edges.

Counter-example (neighbours tried in the listed order): ``s -> a``, ``s -> w``,
``a -> b``, ``b -> w``. DFS goes ``s, a, b, w`` (3 edges); the shortest path ``s, w`` has 1.

``dfs_path`` and ``bfs_path`` return the path each search finds.
"""

from __future__ import annotations

from collections import deque

__all__ = [
    "bfs_path",
    "dfs_path",
]


def dfs_path(graph: dict[str, list[str]], s: str, w: str) -> list[str] | None:
    """Return the first path to ``w`` found by DFS (not necessarily the shortest).

    Examples:
        >>> g = {"s": ["a", "w"], "a": ["b"], "b": ["w"], "w": []}
        >>> dfs_path(g, "s", "w")
        ['s', 'a', 'b', 'w']
    """
    parent: dict[str, str | None] = {s: None}
    stack = [(s, iter(graph[s]))]
    while stack:
        u, neighbours = stack[-1]
        if u == w:
            path = [u]
            while parent[path[-1]] is not None:
                path.append(parent[path[-1]])
            return path[::-1]
        for v in neighbours:
            if v not in parent:
                parent[v] = u
                stack.append((v, iter(graph[v])))
                break
        else:
            stack.pop()
    return None


def bfs_path(graph: dict[str, list[str]], s: str, w: str) -> list[str] | None:
    """Return a path to ``w`` with the fewest edges.

    Examples:
        >>> g = {"s": ["a", "w"], "a": ["b"], "b": ["w"], "w": []}
        >>> bfs_path(g, "s", "w"), len(dfs_path(g, "s", "w")) > len(bfs_path(g, "s", "w"))
        (['s', 'w'], True)
    """
    parent: dict[str, str | None] = {s: None}
    queue = deque([s])
    while queue:
        u = queue.popleft()
        if u == w:
            path = [u]
            while parent[path[-1]] is not None:
                path.append(parent[path[-1]])
            return path[::-1]
        for v in graph[u]:
            if v not in parent:
                parent[v] = u
                queue.append(v)
    return None


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
