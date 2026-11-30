"""Group cities into states with Disjoint Sets (Problems 2 and 3).

Problem
-------
* Problem 2: given the table ``R`` (``R[i][j] = 1`` iff cities ``i`` and ``j`` are in the
  same state), use the Disjoint Sets ADT to put every city in a set so that two
  cities share a set **iff** they are in the same state.
* Problem 3: once the cities are stored in the ADT, how do we check whether two
  cities ``c_i`` and ``c_j`` are in the same state?

Solutions
---------
``group_cities`` (Problem 2)
    Start with every city in its own set. For city ``i``, scan the *earlier* cities
    ``j < i`` and stop at the **first** one that is in the same state: city ``i`` is then
    united with that city's set and no further comparison is needed, because all the
    earlier cities of that state are already in one set (transitivity). The sets use
    union by height with a loop-based ``FIND``. The union-find work is cheap; the
    table scan is Theta(n^2) in the worst case (every city in a different state).
``same_state`` (Problem 3)
    ``c_i`` and ``c_j`` are in the same state **iff** ``FIND(c_i) == FIND(c_j)``.
    O(log n), no table needed any more.
``state_groups``
    Lists the cities of every state, for display.

The parent array uses the convention of union by height: a root holds the negative of
its tree's height; every other entry is the parent's index.
"""

from __future__ import annotations

from collections.abc import Sequence

__all__ = [
    "group_cities",
    "same_state",
    "state_groups",
]


def _find(parent: list[int], x: int) -> int:
    while parent[x] >= 0:
        x = parent[x]
    return x


def _union_by_height(parent: list[int], root1: int, root2: int) -> None:
    height1, height2 = -parent[root1], -parent[root2]
    if height1 < height2:
        parent[root1] = root2
    elif height1 > height2:
        parent[root2] = root1
    else:
        parent[root1] = root2
        parent[root2] = -(height2 + 1)


def group_cities(R: Sequence[Sequence[int]]) -> list[int]:
    """Return the parent array (union by height) of the cities grouped by state.

    Raises:
        ValueError: If ``R`` is not a square table.

    Examples:
        >>> states = ["TX", "CA", "TX", "NY", "CA", "TX"]
        >>> R = [[1 if a == b else 0 for b in states] for a in states]
        >>> parent = group_cities(R)
        >>> state_groups(parent)
        [[0, 2, 5], [1, 4], [3]]
        >>> same_state(parent, 0, 5), same_state(parent, 1, 3)
        (True, False)
        >>> group_cities([[1, 0], [0]])
        Traceback (most recent call last):
            ...
        ValueError: R must be a square table
    """
    n = len(R)
    if any(len(row) != n for row in R):
        raise ValueError("R must be a square table")
    parent = [-1] * n  # every city is a root of height 1
    for i in range(n):
        for j in range(i):
            if R[i][j] == 1:
                root_i, root_j = _find(parent, i), _find(parent, j)
                if root_i != root_j:
                    _union_by_height(parent, root_i, root_j)
                break  # city i is now in the right set
    return parent


def same_state(parent: list[int], ci: int, cj: int) -> bool:
    """Return True if cities ``ci`` and ``cj`` are in the same state (Problem 3).

    Examples:
        >>> same_state([-1, 0, -1], 0, 1), same_state([-1, 0, -1], 0, 2)
        (True, False)
    """
    return _find(parent, ci) == _find(parent, cj)


def state_groups(parent: list[int]) -> list[list[int]]:
    """Return the cities of every state, each list sorted, ordered by first city."""
    groups: dict[int, list[int]] = {}
    for city in range(len(parent)):
        groups.setdefault(_find(parent, city), []).append(city)
    return sorted(groups.values())


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
