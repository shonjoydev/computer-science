"""Count the simple paths between two vertices (Problem 11).

Problem
-------
Count the total number of simple paths (no repeated vertex) between a source ``s`` and a
destination ``d`` in a graph ``G``.

Solution
--------
**Backtracking DFS**: extend the current path by every neighbour that is not already on it;
reaching ``d`` counts one path (the path is not extended beyond ``d``); then un-mark the vertex
and try the next neighbour. Marks are removed on the way back, unlike an ordinary DFS, so
the same vertex can occur on many different paths. The number of simple paths can be
exponential (the complete graph ``K_n`` has ``sum_{k=0}^{n-2} (n-2)! / (n-2-k)!`` of them
between two vertices), and counting them is #P-complete in general, so the running time is
exponential in the worst case.

In a **DAG** every path is simple and the count obeys ``paths(u) = sum(paths(v) for v in
successors(u))``, which dynamic programming (memoisation) computes in O(V + E).

``count_simple_paths`` counts, ``all_simple_paths`` enumerates them and
``count_paths_dag`` is the DAG version. ``s == d`` has exactly one path, the empty one.
"""

from __future__ import annotations

from collections.abc import Hashable, Iterable, Iterator, Mapping
from typing import TypeVar

__all__ = [
    "all_simple_paths",
    "count_paths_dag",
    "count_simple_paths",
]


V = TypeVar("V", bound=Hashable)


def all_simple_paths(graph: Mapping[V, Iterable[V]], s: V, d: V) -> Iterator[list[V]]:
    """Yield every simple path from ``s`` to ``d`` (iterative backtracking).

    Examples:
        >>> g = {"s": ["a", "b"], "a": ["b", "d"], "b": ["d"], "d": []}
        >>> sorted(all_simple_paths(g, "s", "d"))
        [['s', 'a', 'b', 'd'], ['s', 'a', 'd'], ['s', 'b', 'd']]
        >>> list(all_simple_paths(g, "d", "d")), list(all_simple_paths(g, "d", "s"))
        ([['d']], [])
    """
    if s == d:
        yield [s]
        return
    path = [s]
    on_path = {s}
    stack = [iter(graph.get(s, ()))]
    while stack:
        for v in stack[-1]:
            if v in on_path:
                continue
            if v == d:
                yield path + [v]
                continue
            path.append(v)
            on_path.add(v)
            stack.append(iter(graph.get(v, ())))
            break
        else:  # all neighbours tried: backtrack and release the vertex
            stack.pop()
            on_path.discard(path.pop())


def count_simple_paths(graph: Mapping[V, Iterable[V]], s: V, d: V) -> int:
    """Return the number of simple paths from ``s`` to ``d``.

    Examples:
        >>> k4 = {u: [v for v in range(4) if v != u] for u in range(4)}
        >>> count_simple_paths(k4, 0, 3)           # 1 + 2 + 2
        5
        >>> count_simple_paths({1: [2], 2: [1]}, 1, 2)
        1
    """
    return sum(1 for _ in all_simple_paths(graph, s, d))


def count_paths_dag(graph: Mapping[V, Iterable[V]], s: V, d: V) -> int:
    """Count the paths from ``s`` to ``d`` in a DAG in O(V + E) by dynamic programming.

    The graph must be acyclic (otherwise the count would be infinite).

    Examples:
        >>> g = {"s": ["a", "b"], "a": ["b", "d"], "b": ["d"], "d": []}
        >>> count_paths_dag(g, "s", "d")
        3
        >>> ladder = {i: [i + 1, i + 2] for i in range(40)}      # Fibonacci-many paths
        >>> count_paths_dag(ladder, 0, 41)
        102334155
    """
    memo: dict[V, int] = {d: 1}
    stack = [s]
    while stack:
        u = stack[-1]
        if u in memo:
            stack.pop()
            continue
        pending = [v for v in graph.get(u, ()) if v not in memo]
        if pending:
            stack.extend(pending)
        else:
            memo[u] = sum(memo[v] for v in graph.get(u, ()))
            stack.pop()
    return memo[s]


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
