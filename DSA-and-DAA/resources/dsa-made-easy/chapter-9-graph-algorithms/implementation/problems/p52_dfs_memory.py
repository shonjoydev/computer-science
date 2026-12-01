"""Worst-case memory usage of DFS (Problem 52).

Problem
-------
What is the worst-case memory usage of Depth First Search?

Solution
--------
**O(V)**: the search keeps the vertices of the *current path* (the call stack of the
recursive version, or the explicit stack of the iterative one), plus an O(V) visited set.
The path can be as long as ``V`` vertices when the graph is a single long chain
(``v1 - v2 - ... - vn``): then the stack holds all of them at once. On a *star* or a
complete binary tree it stays tiny (depth 2 and ``log V``): the memory is the **depth of the
search**, not the size of the graph. (It does not depend on ``E`` for the stack, but
visiting a vertex still examines all its edges.)

A practical consequence in Python: the recursive formulation raises ``RecursionError`` at
about 1,000 nested calls, long before memory runs out; the iterative version has no such
limit.

``dfs_peak_depth`` measures the deepest the search goes (the stack size); ``recursion_overflows``
runs the recursive DFS on a path graph and reports whether it overflows.
"""

from __future__ import annotations

__all__ = [
    "dfs_peak_depth",
    "recursion_overflows",
]


def dfs_peak_depth(graph: dict[int, list[int]], start: int) -> int:
    """Return the maximum number of vertices on the DFS stack (iterative DFS).

    Examples:
        >>> chain = {i: [i + 1] for i in range(99)}; chain[99] = []
        >>> star = {0: list(range(1, 100)), **{i: [] for i in range(1, 100)}}
        >>> dfs_peak_depth(chain, 0), dfs_peak_depth(star, 0)
        (100, 2)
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


def recursion_overflows(n: int) -> bool:
    """Run a *recursive* DFS on the path ``0 - 1 - ... - (n - 1)``; True on ``RecursionError``.

    Examples:
        >>> recursion_overflows(100), recursion_overflows(50_000)
        (False, True)
    """
    graph = {i: [i + 1] for i in range(n - 1)}
    graph[n - 1] = []
    visited: set[int] = set()

    def visit(u: int) -> None:
        visited.add(u)
        for v in graph[u]:
            if v not in visited:
                visit(v)

    try:
        visit(0)
    except RecursionError:
        return True
    return False


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
