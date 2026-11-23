"""Maximum element of a min-heap (Problem 7).

Problem
-------
Find the maximum element of a min-heap stored in an array.

Solution
--------
In a min-heap every internal node is at most as large as its children, so the
maximum must be a *leaf*. With 0-based indices the leaves are
``n // 2 .. n - 1`` (the last internal node is the parent of the last element),
so scanning only that half costs O(n) comparisons instead of examining the whole
array, still O(n) overall: no ordering information helps beyond the leaf test.
"""

from __future__ import annotations

from collections.abc import Sequence

__all__ = [
    "max_in_min_heap",
]


def max_in_min_heap(heap: Sequence[float]) -> float:
    """Return the maximum element of a min-heap given as an array.

    Raises:
        ValueError: If the heap is empty.

    Examples:
        >>> max_in_min_heap([1, 3, 2, 7, 4, 6, 5])
        7
    """
    if not heap:
        raise ValueError("an empty heap has no maximum")
    return max(heap[len(heap) // 2 :])


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
