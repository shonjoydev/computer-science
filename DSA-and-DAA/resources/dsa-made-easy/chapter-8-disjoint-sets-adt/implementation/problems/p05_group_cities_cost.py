"""Running time of the city-grouping algorithm (Problems 5 and 6).

Problem
-------
The algorithm of Problem 2 puts ``n`` cities into sets: for city ``i`` it scans the
earlier cities ``j < i`` until the first one in the same state and unites the two
sets.

* Problem 5: what is its worst-case running time with **union by rank (height)**?
* Problem 6: what is it **without** union by rank?

Answer
------
Both are **Theta(n^2)**, but for different reasons, and the experiment below counts
them separately:

* ``lookups``: reads of the table ``R``. If all cities are in different states, city
  ``i`` scans all ``i`` earlier cities, giving ``n * (n - 1) / 2`` reads. This term
  alone is Theta(n^2) and does not depend on the tree at all.
* ``find_steps``: parent pointers followed. Whenever a union is made, **city i is a
  singleton**: it has not been touched yet because unions only involve earlier cities
  ``j < i``. With union by rank the singleton goes under an existing root, so every
  tree has height at most 2 (nodes) and each find follows at most one pointer:
  O(n) in total. Without the rank rule the result depends on the *order of the
  arguments*:

  - singleton under the other root (``"singleton_under_root"``): trees are stars, each
    find follows at most one pointer, O(n) in total, the same as with rank;
  - root under the singleton (``"root_under_singleton"``, the textbook ``UNION(c_j, c_i)``
    that makes the first argument a child of the second): the trees become **chains**
    (all cities in one state: ``(n - 1)(n - 2) / 2`` pointers followed), but even then
    the total is O(n^2).

So the running time is Theta(n^2) in every case (the worst case being the table scan,
or the chain). Without union by rank it is only safe to say "Theta(n^2) here", while
for general sequences of operations the rank rule is what keeps ``find`` logarithmic.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Literal, NamedTuple

__all__ = [
    "GroupingCost",
    "Policy",
    "all_different",
    "all_same",
    "group_cities_with_cost",
    "partition",
]


Policy = Literal["rank", "singleton_under_root", "root_under_singleton"]


class GroupingCost(NamedTuple):
    """Operation counts of one run: table reads, parent pointers followed, links made."""

    lookups: int
    find_steps: int
    links: int


def all_different(n: int) -> list[list[int]]:
    """Return the table for ``n`` cities that are all in different states (identity matrix)."""
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def all_same(n: int) -> list[list[int]]:
    """Return the table for ``n`` cities that are all in one state."""
    return [[1] * n for _ in range(n)]


def group_cities_with_cost(
    R: Sequence[Sequence[int]], policy: Policy = "rank"
) -> tuple[list[int], GroupingCost]:
    """Run the grouping algorithm with the given linking ``policy`` and count the work.

    Returns the parent array (a root is its own parent) and the :class:`GroupingCost`.

    Examples:
        >>> n = 6
        >>> parent, cost = group_cities_with_cost(all_different(n))
        >>> cost.lookups == n * (n - 1) // 2, cost.find_steps, cost.links
        (True, 0, 0)
        >>> _, rank = group_cities_with_cost(all_same(n), "rank")
        >>> _, star = group_cities_with_cost(all_same(n), "singleton_under_root")
        >>> _, chain = group_cities_with_cost(all_same(n), "root_under_singleton")
        >>> rank.find_steps <= n, star.find_steps, chain.find_steps == (n - 1) * (n - 2) // 2
        (True, 0, True)
        >>> states = ["a", "b", "a", "c", "b"]
        >>> table = [[int(x == y) for y in states] for x in states]
        >>> for policy in ("rank", "singleton_under_root", "root_under_singleton"):
        ...     print(partition(group_cities_with_cost(table, policy)[0]))
        [[0, 2], [1, 4], [3]]
        [[0, 2], [1, 4], [3]]
        [[0, 2], [1, 4], [3]]
    """
    n = len(R)
    parent = list(range(n))
    height = [1] * n
    steps = lookups = links = 0

    def find(x: int) -> int:
        nonlocal steps
        while parent[x] != x:
            x = parent[x]
            steps += 1
        return x

    for i in range(n):
        for j in range(i):
            lookups += 1
            if R[i][j] == 1:
                root_i, root_j = find(i), find(j)
                if root_i != root_j:
                    links += 1
                    if policy == "rank":
                        if height[root_i] > height[root_j]:
                            root_i, root_j = root_j, root_i
                        parent[root_i] = root_j  # the shorter (or equal) tree goes under
                        if height[root_i] == height[root_j]:
                            height[root_j] += 1
                    elif policy == "singleton_under_root":
                        parent[root_i] = root_j
                    else:  # root_under_singleton
                        parent[root_j] = root_i
                break
    return parent, GroupingCost(lookups, steps, links)


def partition(parent: list[int]) -> list[list[int]]:
    """Return the cities of every set as sorted lists, ordered by first city."""
    groups: dict[int, list[int]] = {}
    for city in range(len(parent)):
        root = city
        while parent[root] != root:
            root = parent[root]
        groups.setdefault(root, []).append(city)
    return sorted(groups.values())


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
