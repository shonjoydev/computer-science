"""k-th smallest element of a min-heap (Problems 15 and 16).

Problem
-------
Find the k-th smallest element (``k = 1`` is the minimum) of a min-heap given as
an array. The heap must not be modified.

Solutions
---------
``kth_smallest_naive`` (Problem 15)
    Delete the minimum ``k`` times from a copy of the heap. O(k log n), O(n)
    space for the copy.
``kth_smallest_efficient`` (Problem 16)
    Keep a *candidate* min-heap of ``(value, index)`` pairs, starting with the
    root. Each of the ``k`` rounds removes the smallest candidate and adds its
    two children from the original heap. The candidates never exceed ``k + 1``
    entries, so this is O(k log k) time and O(k) space, independent of ``n``.

``ValueError`` is raised unless ``1 <= k <= n``.
"""

from __future__ import annotations

import heapq
from collections.abc import Sequence
from typing import Any, Protocol, TypeVar

__all__ = [
    "kth_smallest_efficient",
    "kth_smallest_naive",
]


class _SupportsLessThan(Protocol):
    def __lt__(self, other: Any) -> bool: ...


T = TypeVar("T", bound=_SupportsLessThan)


def _check_rank(k: int, size: int) -> None:
    if not 1 <= k <= size:
        raise ValueError(f"k must be between 1 and {size}")


def kth_smallest_naive(min_heap: Sequence[T], k: int) -> T:
    """Return the k-th smallest element (1-based) by deleting the minimum ``k`` times.

    Raises:
        ValueError: If ``k`` is not in ``1..len(min_heap)``.

    Examples:
        >>> kth_smallest_naive([1, 3, 2, 7, 4, 6, 5], 3)
        3
    """
    _check_rank(k, len(min_heap))
    work = list(min_heap)  # a copy that can be consumed
    value = work[0]
    for _ in range(k):
        value = heapq.heappop(work)
    return value


def kth_smallest_efficient(min_heap: Sequence[T], k: int) -> T:
    """Return the k-th smallest element (1-based) in O(k log k) with a candidate heap.

    Raises:
        ValueError: If ``k`` is not in ``1..len(min_heap)``.

    Examples:
        >>> kth_smallest_efficient([1, 3, 2, 7, 4, 6, 5], 3)
        3
    """
    _check_rank(k, len(min_heap))
    candidates = [(min_heap[0], 0)]
    value = min_heap[0]
    for _ in range(k):
        value, index = heapq.heappop(candidates)
        for child in (2 * index + 1, 2 * index + 2):
            if child < len(min_heap):
                heapq.heappush(candidates, (min_heap[child], child))
    return value


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
