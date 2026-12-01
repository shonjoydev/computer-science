"""Universal sink detection in O(V) (Problem 51).

Problem
-------
A **universal sink** of a directed graph is a vertex with **in-degree V - 1** and
**out-degree 0**: every other vertex points to it and it points to nothing. Given the
adjacency matrix, decide whether the graph has one in **O(V)** time (the matrix has V^2
cells, so the algorithm must not look at most of them).

Solution
--------
There is at most one universal sink (two of them would each have to point to the other).
Keep two indices ``i`` (candidate row) and ``j`` (column) starting at 0 and look at
``A[i][j]``:

* ``A[i][j] = 1``: ``i`` has an out-edge, so ``i`` is **not** a sink: move to ``i + 1``;
* ``A[i][j] = 0``: there is no edge ``i -> j``, so ``j`` is **not** a sink (a sink needs an edge
  from every other vertex): move to ``j + 1``.

Each step discards one vertex, so after at most ``2V`` steps one of the indices has run off
the end. If ``i`` did, no vertex can be the sink. Otherwise ``i`` is the only vertex that
survived as a candidate, and one more pass checks its row (all 0) and column (all 1 except
the diagonal): O(V). Total **O(V)**.

``find_universal_sink`` implements this; ``find_universal_sink_bruteforce`` checks every
vertex in O(V^2) for comparison.
"""

from __future__ import annotations

__all__ = [
    "find_universal_sink",
    "find_universal_sink_bruteforce",
]


def find_universal_sink(matrix: list[list[int]]) -> int | None:
    """Return the universal sink of a directed graph, or None (O(V) matrix probes).

    Examples:
        >>> A = [[0, 1, 0], [0, 0, 0], [0, 1, 0]]        # 0 -> 1 and 2 -> 1; vertex 1 is the sink
        >>> find_universal_sink(A)
        1
        >>> find_universal_sink([[0, 1], [1, 0]]) is None
        True
        >>> find_universal_sink([[0]]), find_universal_sink([])
        (0, None)
    """
    n = len(matrix)
    i = j = 0
    while i < n and j < n:
        if matrix[i][j]:
            i += 1  # i has an outgoing edge: not a sink
        else:
            j += 1  # no edge i -> j: j cannot be a sink
    if i >= n:
        return None
    for k in range(n):  # verify the single remaining candidate
        if matrix[i][k] or (k != i and not matrix[k][i]):
            return None
    return i


def find_universal_sink_bruteforce(matrix: list[list[int]]) -> int | None:
    """Return the universal sink by testing every vertex (O(V^2)).

    Examples:
        >>> find_universal_sink_bruteforce([[0, 1, 0], [0, 0, 0], [0, 1, 0]])
        1
    """
    n = len(matrix)
    for v in range(n):
        if not any(matrix[v]) and all(matrix[u][v] for u in range(n) if u != v):
            return v
    return None


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
