"""Simple path from source to destination with an adjacency matrix (Problem 10).

Problem
-------
Check whether a graph ``G`` given as an adjacency matrix has a simple path from a source
``s`` to a destination ``d``.

Solution
--------
A walk from ``s`` to ``d`` exists iff a *simple* path exists (cut out any repeated
vertex), so the question is plain reachability: search from ``s`` and see whether ``d`` is
reached. A DFS never revisits a vertex, so the path it finds along the way is automatically
simple. With a matrix, listing the neighbours of a vertex costs O(V), so the search takes
**O(V^2)** time and O(V) space (it would be O(V + E) with adjacency lists).

``has_simple_path`` answers yes/no; ``find_simple_path`` also returns the path. The search is
iterative.
"""

from __future__ import annotations

__all__ = [
    "find_simple_path",
    "has_simple_path",
]


def find_simple_path(matrix: list[list[int]], s: int, d: int) -> list[int] | None:
    """Return a simple path from ``s`` to ``d`` as a vertex list, or None if none exists.

    ``matrix[u][v]`` is non-zero iff there is an edge ``u -> v``.

    Examples:
        >>> A = [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0], [1, 0, 0, 0]]
        >>> find_simple_path(A, 0, 2), find_simple_path(A, 0, 3), find_simple_path(A, 3, 2)
        ([0, 1, 2], None, [3, 0, 1, 2])
        >>> find_simple_path(A, 1, 1)
        [1]
    """
    n = len(matrix)
    parent = {s: None}
    stack = [s]
    while stack:
        u = stack.pop()
        if u == d:
            path = [u]
            while parent[path[-1]] is not None:
                path.append(parent[path[-1]])
            return path[::-1]
        for v in range(n):  # scanning a matrix row costs O(V)
            if matrix[u][v] and v not in parent:
                parent[v] = u
                stack.append(v)
    return None


def has_simple_path(matrix: list[list[int]], s: int, d: int) -> bool:
    """Return True if a (simple) path from ``s`` to ``d`` exists. O(V^2).

    Examples:
        >>> has_simple_path([[0, 1], [0, 0]], 0, 1), has_simple_path([[0, 1], [0, 0]], 1, 0)
        (True, False)
    """
    return find_simple_path(matrix, s, d) is not None


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
