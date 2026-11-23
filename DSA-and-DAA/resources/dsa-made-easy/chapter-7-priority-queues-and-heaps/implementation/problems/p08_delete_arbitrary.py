"""Delete an arbitrary element from a min-heap (Problems 8 and 9).

Problem
-------
* Problem 8: delete the element with a given key ``x`` from a min-heap.
* Problem 9: delete the element at a given index ``i``.

Solutions
---------
``delete_at`` (Problem 9)
    Replace ``heap[i]`` by the last element, shrink the heap, then repair the
    heap property. The moved element came from a different subtree, so it may be
    too *small* for its new parent (percolate it up) or too *large* for its new
    children (percolate it down); exactly one of the two is needed. O(log n).
``delete_key`` (Problem 8)
    Search the key linearly, O(n), then call ``delete_at``: O(n) overall.
"""

from __future__ import annotations

from typing import Any, Protocol, TypeVar

__all__ = [
    "delete_at",
    "delete_key",
]


class _SupportsLessThan(Protocol):
    def __lt__(self, other: Any) -> bool: ...


T = TypeVar("T", bound=_SupportsLessThan)


def _percolate_up(heap: list[T], i: int) -> None:
    item = heap[i]
    while i > 0 and item < heap[(i - 1) // 2]:
        heap[i] = heap[(i - 1) // 2]
        i = (i - 1) // 2
    heap[i] = item


def _percolate_down(heap: list[T], i: int) -> None:
    size = len(heap)
    while True:
        smallest = i
        left, right = 2 * i + 1, 2 * i + 2
        if left < size and heap[left] < heap[smallest]:
            smallest = left
        if right < size and heap[right] < heap[smallest]:
            smallest = right
        if smallest == i:
            return
        heap[i], heap[smallest] = heap[smallest], heap[i]
        i = smallest


def delete_at(heap: list[T], index: int) -> T:
    """Remove and return ``heap[index]`` from a min-heap, in place. O(log n).

    Raises:
        IndexError: If ``index`` is outside the heap.

    Examples:
        >>> heap = [1, 5, 2, 6, 7, 3, 4]
        >>> delete_at(heap, 1)
        5
        >>> heap
        [1, 4, 2, 6, 7, 3]
    """
    if not 0 <= index < len(heap):
        raise IndexError("heap index out of range")
    removed = heap[index]
    last = heap.pop()
    if index < len(heap):  # the removed element was not the last one
        heap[index] = last
        if index > 0 and last < heap[(index - 1) // 2]:
            _percolate_up(heap, index)
        else:
            _percolate_down(heap, index)
    return removed


def delete_key(heap: list[T], key: T) -> bool:
    """Delete one occurrence of ``key`` from a min-heap, in place. O(n).

    Returns:
        ``True`` if the key was found and deleted, ``False`` otherwise.

    Examples:
        >>> heap = [1, 5, 2, 6, 7, 3, 4]
        >>> delete_key(heap, 4), delete_key(heap, 99)
        (True, False)
        >>> heap
        [1, 5, 2, 6, 7, 3]
    """
    for index, value in enumerate(heap):
        if value == key:
            delete_at(heap, index)
            return True
    return False


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
