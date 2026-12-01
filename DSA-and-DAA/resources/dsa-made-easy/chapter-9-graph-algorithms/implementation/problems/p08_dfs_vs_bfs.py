"""Differences between DFS and BFS (Problem 8).

Problem
-------
Compare Depth First Search and Breadth First Search.

Solution
--------
==========================  =============================  ===============================
                            DFS                            BFS
==========================  =============================  ===============================
Data structure              stack (or recursion)           queue
Order                       as deep as possible first      level by level
Time (adjacency list)       O(V + E)                       O(V + E)
Extra space                 O(depth of the search)         O(width of the widest level)
Shortest paths (unweighted) not guaranteed                 **yes** (fewest edges)
Typical uses                cycle detection, topological   shortest paths, connected
                            sort, SCC, cut vertices        components, level order, bipartiteness
==========================  =============================  ===============================

Memory can differ dramatically: on a complete binary tree of height ``h`` DFS keeps
``h + 1`` vertices on its stack while BFS must hold a whole level of ``2**h`` vertices;
on a path graph it is the other way round (DFS needs all ``V``, BFS one).

``dfs_peak_stack`` and ``bfs_peak_queue`` run the two searches and report the largest
number of vertices held at any moment; ``complete_binary_tree`` and ``path_graph`` build
the two extreme inputs.
"""

from __future__ import annotations

from collections import deque

__all__ = [
    "bfs_peak_queue",
    "complete_binary_tree",
    "dfs_peak_stack",
    "path_graph",
]


def complete_binary_tree(height: int) -> dict[int, list[int]]:
    """Return a complete binary tree of the given height.

    Heap numbering: the children of vertex ``i`` are ``2i + 1`` and ``2i + 2``.
    """
    n = 2 ** (height + 1) - 1
    return {i: [c for c in (2 * i + 1, 2 * i + 2) if c < n] for i in range(n)}


def path_graph(n: int) -> dict[int, list[int]]:
    """Return the path ``0 - 1 - ... - (n - 1)`` (a directed chain, for simplicity)."""
    return {i: [i + 1] if i + 1 < n else [] for i in range(n)}


def dfs_peak_stack(graph: dict[int, list[int]], start: int) -> int:
    """Return the maximum number of vertices on the DFS stack at once.

    Examples:
        >>> dfs_peak_stack(complete_binary_tree(4), 0), dfs_peak_stack(path_graph(50), 0)
        (5, 50)
    """
    visited = {start}
    stack = [iter(graph[start])]
    peak = 1
    while stack:
        for v in stack[-1]:
            if v not in visited:
                visited.add(v)
                stack.append(iter(graph[v]))
                peak = max(peak, len(stack))
                break
        else:
            stack.pop()
    return peak


def bfs_peak_queue(graph: dict[int, list[int]], start: int) -> int:
    """Return the maximum number of vertices waiting in the BFS queue at once.

    Examples:
        >>> bfs_peak_queue(complete_binary_tree(4), 0), bfs_peak_queue(path_graph(50), 0)
        (16, 1)
    """
    visited = {start}
    queue = deque([start])
    peak = 1
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if v not in visited:
                visited.add(v)
                queue.append(v)
        peak = max(peak, len(queue))
    return peak


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
