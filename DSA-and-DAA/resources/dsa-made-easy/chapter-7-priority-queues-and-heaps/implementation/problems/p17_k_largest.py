"""The k largest elements of a max-heap (Problems 17 and 18).

Problem
-------
Return the ``k`` largest elements of a max-heap, largest first. The heap passed
in must not be modified.

Solutions
---------
``k_largest_naive`` (Problem 17)
    Delete the maximum ``k`` times from a copy. O(k log n).
``k_largest_efficient`` (Problem 18)
    Keep a candidate max-heap of ``(value, index)`` pairs, starting with the root;
    each round takes the best candidate and adds its two children from the
    original heap. O(k log k) time, O(k) space.

``k <= 0`` gives an empty list; ``k`` larger than the heap gives every element.
"""

from __future__ import annotations

import heapq
from collections.abc import Sequence
from typing import Any, Protocol, TypeVar

__all__ = [
    "k_largest_efficient",
    "k_largest_naive",
]


class _SupportsLessThan(Protocol):
    def __lt__(self, other: Any) -> bool: ...


T = TypeVar("T", bound=_SupportsLessThan)


def _percolate_down_max(heap: list[T], i: int) -> None:
    size = len(heap)
    while True:
        largest = i
        left, right = 2 * i + 1, 2 * i + 2
        if left < size and heap[largest] < heap[left]:
            largest = left
        if right < size and heap[largest] < heap[right]:
            largest = right
        if largest == i:
            return
        heap[i], heap[largest] = heap[largest], heap[i]
        i = largest


def k_largest_naive(max_heap: Sequence[T], k: int) -> list[T]:
    """Return the ``k`` largest elements, largest first, by deleting the maximum ``k`` times.

    ``k <= 0`` gives an empty list and ``k`` larger than the heap gives every element.

    Examples:
        >>> k_largest_naive([9, 8, 7, 2, 5, 1], 3)
        [9, 8, 7]
    """
    work = list(max_heap)
    result: list[T] = []
    for _ in range(max(0, min(k, len(work)))):
        result.append(work[0])
        last = work.pop()
        if work:
            work[0] = last
            _percolate_down_max(work, 0)
    return result


def k_largest_efficient(max_heap: Sequence[float], k: int) -> list[float]:
    """Return the ``k`` largest elements, largest first, in O(k log k).

    Examples:
        >>> k_largest_efficient([9, 8, 7, 2, 5, 1], 3)
        [9, 8, 7]
        >>> k_largest_efficient([], 3)
        []
    """
    if k <= 0 or not max_heap:
        return []
    candidates = [(-max_heap[0], 0)]  # negated values turn heapq into a max-heap
    result: list[float] = []
    for _ in range(min(k, len(max_heap))):
        negated, index = heapq.heappop(candidates)
        result.append(-negated)
        for child in (2 * index + 1, 2 * index + 2):
            if child < len(max_heap):
                heapq.heappush(candidates, (-max_heap[child], child))
    return result


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
