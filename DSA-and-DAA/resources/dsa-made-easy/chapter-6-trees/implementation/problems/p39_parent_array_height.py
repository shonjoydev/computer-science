"""Height of a tree given as a parent array (Problem 39).

Problem
-------
``parents[i]`` is the parent of node ``i`` and the root has parent ``-1``.
Return the height (depth, in edges) of the tree. For
``[-1, 0, 1, 6, 6, 0, 0, 2, 7]`` the answer is 4: node 8 lies on the path
``8 -> 7 -> 2 -> 1 -> 0``.

Solutions
---------
``tree_height``
    Start at every node and climb to the root, keeping the longest climb.
    O(n^2) time (a skewed tree re-climbs the same chain), O(1) space.
``tree_height_memo``
    Remembers the depth of every node already seen, so each node is resolved
    once. O(n) time, O(n) space.

Both validate the array: exactly one root, parents in range, and no cycles.
"""

from __future__ import annotations

from collections.abc import Sequence

__all__ = [
    "tree_height",
    "tree_height_memo",
]


def _validate(parents: Sequence[int]) -> None:
    n = len(parents)
    if n == 0:
        raise ValueError("a tree needs at least one node")
    if sum(1 for parent in parents if parent == -1) != 1:
        raise ValueError("a parent array must contain exactly one root (-1)")
    if any(not -1 <= parent < n or parent == index for index, parent in enumerate(parents)):
        raise ValueError("parent index out of range")


def tree_height(parents: Sequence[int]) -> int:
    """Return the height in edges by climbing from every node to the root.

    Raises:
        ValueError: If the array is not a valid parent array.

    Examples:
        >>> tree_height([-1, 0, 1, 6, 6, 0, 0, 2, 7])
        4
        >>> tree_height([-1]), tree_height([1, -1])
        (0, 1)
        >>> tree_height([-1, 2, 1])
        Traceback (most recent call last):
            ...
        ValueError: parent array contains a cycle
    """
    _validate(parents)
    n = len(parents)
    best = 0
    for start in range(n):
        steps, node = 0, start
        while parents[node] != -1:
            node = parents[node]
            steps += 1
            if steps >= n:
                raise ValueError("parent array contains a cycle")
        best = max(best, steps)
    return best


def tree_height_memo(parents: Sequence[int]) -> int:
    """Return the height in edges, computing every node's depth only once.

    Examples:
        >>> tree_height_memo([-1, 0, 1, 6, 6, 0, 0, 2, 7])
        4
        >>> tree_height_memo([3, 3, 3, -1])
        1
        >>> tree_height_memo([-1, 2, 1])
        Traceback (most recent call last):
            ...
        ValueError: parent array contains a cycle
    """
    _validate(parents)
    n = len(parents)
    depth = [-1] * n  # -1 means "not computed yet"
    for start in range(n):
        path: list[int] = []
        node = start
        while node != -1 and depth[node] == -1:
            path.append(node)
            node = parents[node]
            if len(path) > n:
                raise ValueError("parent array contains a cycle")
        known = -1 if node == -1 else depth[node]
        for offset, visited in enumerate(reversed(path), start=1):
            depth[visited] = known + offset
    return max(depth)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
