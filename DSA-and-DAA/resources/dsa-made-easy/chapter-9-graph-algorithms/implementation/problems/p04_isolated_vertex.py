"""Which representation tests for an isolated vertex fastest? (Problem 4).

Problem
-------
Which undirected graph representation is most appropriate for determining whether a
vertex is isolated (has no edges)?

Solution
--------
The **adjacency list**. A vertex is isolated iff its list is empty: **O(1)**. In an
adjacency matrix the whole row has to be scanned for a 1: **O(V)** (for a directed graph
the column too, because in-edges count). An incidence or edge list would need O(E).

``is_isolated_list`` and ``is_isolated_matrix`` return ``(answer, probes)``, where
``probes`` is the number of table cells or list items examined, so the difference can be
seen: the list always needs one probe, the matrix up to ``V``.
"""

from __future__ import annotations

__all__ = [
    "is_isolated_list",
    "is_isolated_matrix",
]


def is_isolated_list(adjacency: list[list[int]], v: int) -> tuple[bool, int]:
    """Return ``(is_isolated, probes)`` using adjacency lists. One probe: ``len`` of the list.

    Examples:
        >>> adjacency = [[1], [0], []]
        >>> is_isolated_list(adjacency, 2), is_isolated_list(adjacency, 0)
        ((True, 1), (False, 1))
    """
    return (len(adjacency[v]) == 0, 1)


def is_isolated_matrix(matrix: list[list[int]], v: int) -> tuple[bool, int]:
    """Return ``(is_isolated, probes)`` using an adjacency matrix (scan row ``v``; stops at a 1).

    Examples:
        >>> matrix = [[0, 1, 0], [1, 0, 0], [0, 0, 0]]
        >>> is_isolated_matrix(matrix, 2), is_isolated_matrix(matrix, 0)
        ((True, 3), (False, 2))
    """
    probes = 0
    for cell in matrix[v]:
        probes += 1
        if cell:
            return (False, probes)
    return (True, probes)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
