"""Merge k sorted lists (Problems 22, 23 and 24).

Problem
-------
Merge ``k`` sorted lists with ``n`` elements in total into one sorted list.

Solutions
---------
``merge_k_sorted_naive`` (Problem 22)
    Merge the first two lists, then the result with the third, and so on.
    The growing result is re-read each time: O(n * k).
``merge_k_sorted_divide_and_conquer`` (Problem 23)
    Merge the lists in pairs, like a tournament: ``log k`` rounds of O(n) work,
    so O(n log k).
``merge_k_sorted_heap`` (Problem 24)
    A min-heap holds the current head of every list as ``(value, list index,
    element index)``. Repeatedly pop the smallest, output it and push the next
    element of the same list. O(n log k) time, O(k) extra space.

Ties keep the list order (the merge is stable).
"""

from __future__ import annotations

import heapq
from collections.abc import Sequence
from typing import Any, Protocol, TypeVar

__all__ = [
    "merge_k_sorted_divide_and_conquer",
    "merge_k_sorted_heap",
    "merge_k_sorted_naive",
]


class _SupportsLessThan(Protocol):
    def __lt__(self, other: Any) -> bool: ...


T = TypeVar("T", bound=_SupportsLessThan)


def _merge_two(a: Sequence[T], b: Sequence[T]) -> list[T]:
    """Merge two sorted sequences; on ties the element from ``a`` comes first."""
    result: list[T] = []
    i = j = 0
    while i < len(a) and j < len(b):
        if b[j] < a[i]:
            result.append(b[j])
            j += 1
        else:
            result.append(a[i])
            i += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result


def merge_k_sorted_naive(lists: Sequence[Sequence[T]]) -> list[T]:
    """Merge the lists one after another into a growing result. O(n * k).

    Examples:
        >>> merge_k_sorted_naive([[1, 4, 7], [2, 5], [3, 6]])
        [1, 2, 3, 4, 5, 6, 7]
    """
    result: list[T] = []
    for current in lists:
        result = _merge_two(result, current)
    return result


def _merge_range(lists: Sequence[Sequence[T]], low: int, high: int) -> list[T]:
    """Merge ``lists[low:high]`` by recursively merging the two halves."""
    if high - low == 0:
        return []
    if high - low == 1:
        return list(lists[low])
    middle = (low + high) // 2
    return _merge_two(_merge_range(lists, low, middle), _merge_range(lists, middle, high))


def merge_k_sorted_divide_and_conquer(lists: Sequence[Sequence[T]]) -> list[T]:
    """Merge the lists with a tournament of pairwise merges. O(n log k).

    Examples:
        >>> merge_k_sorted_divide_and_conquer([[1, 4, 7], [2, 5], [], [3, 6]])
        [1, 2, 3, 4, 5, 6, 7]
    """
    return _merge_range(lists, 0, len(lists))


def merge_k_sorted_heap(lists: Sequence[Sequence[T]]) -> list[T]:
    """Merge the lists with a min-heap holding one head per list. O(n log k).

    Examples:
        >>> merge_k_sorted_heap([[1, 4, 7], [2, 5], [], [3, 6]])
        [1, 2, 3, 4, 5, 6, 7]
        >>> merge_k_sorted_heap([])
        []
    """
    heads = [(current[0], index, 0) for index, current in enumerate(lists) if len(current) > 0]
    heapq.heapify(heads)
    result: list[T] = []
    while heads:
        value, list_index, element_index = heapq.heappop(heads)
        result.append(value)
        following = element_index + 1
        if following < len(lists[list_index]):
            heapq.heappush(heads, (lists[list_index][following], list_index, following))
    return result


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
