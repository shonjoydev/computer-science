"""Binary heap (priority queue) and heapsort.

Problem
-------
Implement the priority queue ADT with a *binary heap*: a complete binary tree in
which every node is ordered with respect to its children. In a **max-heap**
every key is greater than or equal to its children's keys and the maximum sits
at the root; in a **min-heap** every key is less than or equal to its children's
and the minimum sits at the root. Also sort an array with the heap.

Because a heap is a complete binary tree it is stored in a plain array with no
pointers. For the element at 0-based index ``i``:

* parent: ``(i - 1) // 2``
* left child: ``2 * i + 1``
* right child: ``2 * i + 2``

Solutions
---------
``BinaryHeap``
    A max-heap or min-heap on a growable array.

    ======================  ==============  ==============================
    Operation               Time            Chapter name
    ======================  ==============  ==============================
    ``peek``                O(1)            GetMaximum / GetMinimum
    ``insert``              O(log n)        Insert (percolate up)
    ``pop``                 O(log n)        DeleteMax / DeleteMin
    ``BinaryHeap(items)``   O(n)            BuildHeap
    ======================  ==============  ==============================

    ``insert`` appends the key and percolates it *up* while it beats its parent.
    ``pop`` moves the last key to the root and percolates it *down*, swapping
    with the better child. ``BuildHeap`` percolates down every internal node,
    from the last one to the root, which totals O(n) (not O(n log n)), because
    most nodes are near the bottom and move only a few levels.
``heapsort``
    Build a max-heap in place, then repeatedly swap the root (the maximum) with
    the last element of the shrinking heap and percolate the new root down.
    O(n log n) time, O(1) extra space; not stable.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable
from typing import Any, Generic, Protocol, TypeVar

__all__ = [
    "BinaryHeap",
    "heapsort",
    "left_child_index",
    "parent_index",
    "right_child_index",
]


class _SupportsLessThan(Protocol):
    def __lt__(self, other: Any) -> bool: ...


T = TypeVar("T", bound=_SupportsLessThan)


def parent_index(i: int) -> int:
    """Return the index of the parent of the element at index ``i``.

    Raises:
        ValueError: If ``i`` is not positive (the root has no parent).
    """
    if i <= 0:
        raise ValueError("the root has no parent")
    return (i - 1) // 2


def left_child_index(i: int) -> int:
    """Return the index of the left child of ``i`` (it may be past the heap's end)."""
    return 2 * i + 1


def right_child_index(i: int) -> int:
    """Return the index of the right child of ``i`` (it may be past the heap's end)."""
    return 2 * i + 2


def _max_first(a: T, b: T) -> bool:
    """Return ``True`` if ``a`` belongs above ``b`` in a max-heap."""
    return b < a


def _min_first(a: T, b: T) -> bool:
    """Return ``True`` if ``a`` belongs above ``b`` in a min-heap."""
    return a < b


def _percolate_down(array: list[T], i: int, size: int, first: Callable[[T, T], bool]) -> None:
    """Sink ``array[i]`` within ``array[:size]`` until neither child belongs above it."""
    while True:
        best = i
        left, right = left_child_index(i), right_child_index(i)
        if left < size and first(array[left], array[best]):
            best = left
        if right < size and first(array[right], array[best]):
            best = right
        if best == i:
            return
        array[i], array[best] = array[best], array[i]
        i = best


def _percolate_up(array: list[T], i: int, first: Callable[[T, T], bool]) -> None:
    """Float ``array[i]`` up while it belongs above its parent."""
    item = array[i]
    while i > 0:
        parent = parent_index(i)
        if not first(item, array[parent]):
            break
        array[i] = array[parent]  # move the parent down into the hole
        i = parent
    array[i] = item


class BinaryHeap(Generic[T]):
    """A binary max-heap or min-heap stored in an array.

    Args:
        items: Initial keys; they are heapified in O(n) (``BuildHeap``).
        max_heap: ``True`` for a max-heap (default), ``False`` for a min-heap.

    Examples:
        >>> heap = BinaryHeap([3, 1, 4, 1, 5])
        >>> heap.peek(), len(heap)
        (5, 5)
        >>> heap.insert(9)
        >>> [heap.pop() for _ in range(len(heap))]
        [9, 5, 4, 3, 1, 1]
        >>> smallest_first = BinaryHeap([3, 1, 2], max_heap=False)
        >>> smallest_first.pop(), smallest_first.pop()
        (1, 2)
        >>> BinaryHeap().pop()  # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
            ...
        IndexError: pop from empty heap
    """

    def __init__(self, items: Iterable[T] = (), *, max_heap: bool = True) -> None:
        self._first: Callable[[T, T], bool] = _max_first if max_heap else _min_first
        self._array: list[T] = list(items)
        for i in range(len(self._array) // 2 - 1, -1, -1):
            _percolate_down(self._array, i, len(self._array), self._first)

    def __len__(self) -> int:
        return len(self._array)

    def is_empty(self) -> bool:
        """Return ``True`` if the heap holds no keys."""
        return not self._array

    def as_list(self) -> list[T]:
        """Return a copy of the underlying array (heap order, not sorted order)."""
        return list(self._array)

    def peek(self) -> T:
        """Return the top key (maximum or minimum) without removing it. O(1).

        Raises:
            IndexError: If the heap is empty.
        """
        if not self._array:
            raise IndexError("peek from empty heap")
        return self._array[0]

    def insert(self, item: T) -> None:
        """Add ``item`` to the heap. O(log n)."""
        self._array.append(item)
        _percolate_up(self._array, len(self._array) - 1, self._first)

    def pop(self) -> T:
        """Remove and return the top key (DeleteMax / DeleteMin). O(log n).

        Raises:
            IndexError: If the heap is empty.
        """
        if not self._array:
            raise IndexError("pop from empty heap")
        top = self._array[0]
        last = self._array.pop()
        if self._array:
            self._array[0] = last
            _percolate_down(self._array, 0, len(self._array), self._first)
        return top


def heapsort(items: list[T]) -> None:
    """Sort ``items`` in ascending order, in place, using heapsort.

    Examples:
        >>> numbers = [5, 2, 9, 1, 5, 6]
        >>> heapsort(numbers)
        >>> numbers
        [1, 2, 5, 5, 6, 9]
    """
    size = len(items)
    for i in range(size // 2 - 1, -1, -1):  # BuildHeap: a max-heap
        _percolate_down(items, i, size, _max_first)
    for end in range(size - 1, 0, -1):
        items[0], items[end] = items[end], items[0]  # move the maximum to its final place
        _percolate_down(items, 0, end, _max_first)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
