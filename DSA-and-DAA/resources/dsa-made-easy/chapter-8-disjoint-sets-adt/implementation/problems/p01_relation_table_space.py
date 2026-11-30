"""Space needed to store the same-state relation as a table (Problem 1).

Problem
-------
Cities ``c_1 .. c_n``; the relation ``R(c_i, c_j) = 1`` if the two cities are in the
same state and 0 otherwise. How much space does ``R`` need if it is stored as a table?

Solution
--------
A table has one entry for every *pair* of cities, so the space is **Theta(n^2)**:

* the full ``n x n`` matrix has ``n * n`` entries;
* because ``R`` is symmetric and reflexive, only the ``n * (n - 1) / 2`` pairs with
  ``i > j`` carry information, which is still Theta(n^2).

The relation is an *equivalence relation* (reflexive, symmetric, transitive), so it
is fully described by the partition of the cities into states, and that needs only
**Theta(n)** space: one entry per city. The Disjoint Sets ADT stores exactly that
(Problem 2).

``full_table_entries``, ``symmetric_table_entries`` and ``partition_entries`` give the
three counts; ``build_relation_table`` builds the table from a state label per city.
"""

from __future__ import annotations

from collections.abc import Hashable, Sequence

__all__ = [
    "build_relation_table",
    "full_table_entries",
    "partition_entries",
    "symmetric_table_entries",
]


def full_table_entries(n: int) -> int:
    """Return the number of entries of the full ``n x n`` table.

    Examples:
        >>> [full_table_entries(n) for n in (0, 1, 10, 1000)]
        [0, 1, 100, 1000000]
    """
    return n * n


def symmetric_table_entries(n: int) -> int:
    """Return the number of entries needed when symmetry and reflexivity are exploited.

    Examples:
        >>> [symmetric_table_entries(n) for n in (0, 1, 2, 10, 1000)]
        [0, 0, 1, 45, 499500]
    """
    return n * (n - 1) // 2


def partition_entries(n: int) -> int:
    """Return the number of entries of the disjoint-sets (parent array) representation.

    Examples:
        >>> partition_entries(1000)
        1000
    """
    return n


def build_relation_table(states: Sequence[Hashable]) -> list[list[int]]:
    """Build ``R`` from a state label per city: ``R[i][j] = 1`` iff the labels are equal.

    Examples:
        >>> table = build_relation_table(["TX", "CA", "TX"])
        >>> table
        [[1, 0, 1], [0, 1, 0], [1, 0, 1]]
        >>> sum(len(row) for row in table) == full_table_entries(3)
        True
    """
    return [[1 if a == b else 0 for b in states] for a in states]


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
