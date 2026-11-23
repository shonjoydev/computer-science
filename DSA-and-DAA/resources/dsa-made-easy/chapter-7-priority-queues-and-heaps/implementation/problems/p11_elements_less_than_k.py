"""All elements less than k in a min-heap (Problem 11).

Problem
-------
Report every element of a min-heap that is smaller than ``k``, without modifying
the heap and without visiting all of it.

Solution
--------
``elements_less_than``
    Start at the root and walk the tree (PreOrder). A node that is ``>= k``
    cannot have a smaller descendant (children are at least as large as their
    parent), so its whole subtree is skipped. Only the reported elements and
    their immediate children are looked at: O(m) time for ``m`` reported
    elements, O(h) stack. The walk uses an explicit stack, so no recursion is
    involved.
"""

from __future__ import annotations

from collections.abc import Sequence

__all__ = [
    "elements_less_than",
]


def elements_less_than(heap: Sequence[float], k: float) -> list[float]:
    """Return all elements of a min-heap that are less than ``k`` (PreOrder order).

    Examples:
        >>> elements_less_than([1, 3, 2, 7, 4, 6, 5], 5)
        [1, 3, 4, 2]
        >>> elements_less_than([1, 3, 2], 1)
        []
    """
    result: list[float] = []
    stack = [0]
    while stack:
        i = stack.pop()
        if i >= len(heap) or heap[i] >= k:
            continue
        result.append(heap[i])
        stack.append(2 * i + 2)  # pushed first, so the left subtree is visited first
        stack.append(2 * i + 1)
    return result


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
