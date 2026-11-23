"""Array-based binary heap: the building blocks of Section 7.6.

Problem
-------
Store a priority queue in a binary heap kept in an array, and provide the
operations of the priority queue ADT as small, separate functions so that each
step (create, parent/children, heapify, delete, insert, build) can be studied
on its own. ``binary_heap.py`` wraps the same ideas in a class.

Conventions
-----------
* The array starts at index 0: the parent of ``i`` is ``(i - 1) // 2`` and its
  children are ``2 * i + 1`` and ``2 * i + 2``.
* The heap order is decided in one place, ``has_priority``, so every function
  works for both min-heaps and max-heaps.
* Errors are reported with exceptions (or ``None`` for "no such node") instead
  of the C convention of returning ``-1``.
* Percolation is iterative: O(1) extra space and no recursion limit.

Solutions
---------
``create_heap``, ``parent``, ``left_child``, ``right_child``, ``peek``
    O(1) each.
``percolate_down`` (heapify an element)
    Swap the element with its better child until the heap property holds.
    O(log n).
``delete_top``
    Move the last element to the root, shrink the heap, percolate the root down.
    O(log n).
``percolate_up`` / ``insert``
    Put the key at the end and float it up while it beats its parent. O(log n).
``build_heap``
    Percolate down every internal node, from the last one to the root. The sum
    of the heights of all nodes is below ``n`` (Problem 10), so this is **O(n)**,
    not O(n log n).
``destroy_heap``
    Empties the heap and drops its storage; Python's garbage collector does the
    rest.
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass, field
from enum import Enum

__all__ = [
    "Heap",
    "HeapType",
    "build_heap",
    "create_heap",
    "delete_top",
    "destroy_heap",
    "has_priority",
    "insert",
    "left_child",
    "parent",
    "peek",
    "percolate_down",
    "percolate_up",
    "right_child",
]


class HeapType(Enum):
    """Ordering of a heap: the root holds the smallest or the largest key."""

    MIN = 0
    MAX = 1


@dataclass
class Heap:
    """A fixed-capacity binary heap stored in an array.

    Attributes:
        capacity:  Maximum number of elements the heap can hold.
        heap_type: ``HeapType.MIN`` or ``HeapType.MAX``.
        array:     Storage for the elements (only ``array[:count]`` is in use).
        count:     Number of elements currently in the heap.
    """

    capacity: int
    heap_type: HeapType = HeapType.MAX
    array: list[int] = field(init=False, repr=False)
    count: int = field(default=0, init=False)

    def __post_init__(self) -> None:
        if self.capacity < 0:
            raise ValueError("capacity must be non-negative")
        self.array = [0] * self.capacity


def has_priority(h: Heap, a: int, b: int) -> bool:
    """Return True if key ``a`` belongs above key ``b`` in heap ``h``."""
    return a > b if h.heap_type is HeapType.MAX else a < b


def create_heap(capacity: int, heap_type: HeapType = HeapType.MAX) -> Heap:
    """Create an empty heap that can hold up to ``capacity`` elements.

    Examples:
        >>> h = create_heap(8)
        >>> h.count, h.capacity, h.heap_type.name
        (0, 8, 'MAX')
    """
    return Heap(capacity, heap_type)


def parent(h: Heap, i: int) -> int | None:
    """Return the index of the parent of node ``i``, or None if there is none.

    Examples:
        >>> h = create_heap(8)
        >>> build_heap(h, [31, 21, 9, 7, 18, 3, 6])
        >>> parent(h, 2), parent(h, 0), parent(h, 7)
        (0, None, None)
    """
    if i <= 0 or i >= h.count:
        return None
    return (i - 1) // 2


def left_child(h: Heap, i: int) -> int | None:
    """Return the index of the left child of node ``i``, or None if absent.

    Examples:
        >>> h = create_heap(8)
        >>> build_heap(h, [31, 21, 9, 7, 18, 3, 6])
        >>> left_child(h, 2), left_child(h, 3)
        (5, None)
    """
    left = 2 * i + 1
    return left if left < h.count else None


def right_child(h: Heap, i: int) -> int | None:
    """Return the index of the right child of node ``i``, or None if absent.

    Examples:
        >>> h = create_heap(8)
        >>> build_heap(h, [31, 21, 9, 7, 18, 3, 6])
        >>> right_child(h, 2), right_child(h, 3)
        (6, None)
    """
    right = 2 * i + 2
    return right if right < h.count else None


def peek(h: Heap) -> int:
    """Return the root key (maximum or minimum) without removing it.

    Raises:
        IndexError: If the heap is empty.

    Examples:
        >>> h = create_heap(4)
        >>> insert(h, 3); insert(h, 8)
        >>> peek(h)
        8
        >>> peek(create_heap(0))
        Traceback (most recent call last):
            ...
        IndexError: peek from an empty heap
    """
    if h.count == 0:
        raise IndexError("peek from an empty heap")
    return h.array[0]


def percolate_down(h: Heap, i: int) -> None:
    """Sink the element at index ``i`` until the heap property holds below it.

    Examples:
        >>> h = create_heap(7)
        >>> h.array[:7] = [1, 31, 21, 9, 10, 12, 18]  # only the root is out of place
        >>> h.count = 7
        >>> percolate_down(h, 0)
        >>> h.array[:7]
        [31, 10, 21, 9, 1, 12, 18]
    """
    array, count = h.array, h.count
    while True:
        best = i  # index of the key that should sit highest among i and its children
        left, right = 2 * i + 1, 2 * i + 2
        if left < count and has_priority(h, array[left], array[best]):
            best = left
        if right < count and has_priority(h, array[right], array[best]):
            best = right
        if best == i:  # heap property satisfied, stop
            return
        array[i], array[best] = array[best], array[i]
        i = best


def delete_top(h: Heap) -> int:
    """Remove and return the root key (DeleteMax for a max heap, DeleteMin for a min heap).

    Raises:
        IndexError: If the heap is empty.

    Examples:
        >>> h = create_heap(8)
        >>> build_heap(h, [4, 9, 1, 7, 3])
        >>> [delete_top(h) for _ in range(5)]
        [9, 7, 4, 3, 1]
        >>> delete_top(h)
        Traceback (most recent call last):
            ...
        IndexError: delete from an empty heap
    """
    if h.count == 0:
        raise IndexError("delete from an empty heap")
    top = h.array[0]
    h.count -= 1
    if h.count > 0:
        h.array[0] = h.array[h.count]  # move the last element to the root
        percolate_down(h, 0)
    return top


def percolate_up(h: Heap, i: int) -> None:
    """Float the element at index ``i`` up while it belongs above its parent.

    Examples:
        >>> h = create_heap(8)
        >>> h.array[:6] = [16, 14, 10, 8, 7, 19]  # 19 was just appended
        >>> h.count = 6
        >>> percolate_up(h, 5)
        >>> h.array[:6]
        [19, 14, 16, 8, 7, 10]
    """
    array = h.array
    item = array[i]
    while i > 0:
        parent_index = (i - 1) // 2
        if not has_priority(h, item, array[parent_index]):
            break
        array[i] = array[parent_index]  # shift the parent down into the hole
        i = parent_index
    array[i] = item


def insert(h: Heap, key: int) -> None:
    """Insert ``key`` into the heap.

    Raises:
        OverflowError: If the heap is already at capacity.

    Examples:
        >>> h = create_heap(3, HeapType.MIN)
        >>> for key in (5, 2, 8):
        ...     insert(h, key)
        >>> peek(h), h.array[:3]
        (2, [2, 5, 8])
        >>> insert(h, 1)
        Traceback (most recent call last):
            ...
        OverflowError: heap is full
    """
    if h.count >= h.capacity:
        raise OverflowError("heap is full")
    h.array[h.count] = key  # place the new key at the end of the tree
    h.count += 1
    percolate_up(h, h.count - 1)


def destroy_heap(h: Heap | None) -> None:
    """Empty the heap and release its storage. Safe to call with None.

    Examples:
        >>> h = create_heap(4)
        >>> insert(h, 1)
        >>> destroy_heap(h)
        >>> h.count, h.capacity
        (0, 0)
        >>> destroy_heap(None)
    """
    if h is None:
        return
    h.array = []
    h.count = 0
    h.capacity = 0


def build_heap(h: Heap, items: Iterable[int]) -> None:
    """Replace the contents of ``h`` with ``items`` and heapify them in O(n).

    Raises:
        OverflowError: If ``items`` does not fit in the heap's capacity.

    Examples:
        >>> h = create_heap(8)
        >>> build_heap(h, [1, 2, 3, 4, 5, 6, 7])
        >>> h.array[:7]
        [7, 5, 6, 4, 2, 1, 3]
        >>> build_heap(create_heap(2), [1, 2, 3])
        Traceback (most recent call last):
            ...
        OverflowError: items exceed heap capacity
    """
    keys = list(items)
    if len(keys) > h.capacity:
        raise OverflowError("items exceed heap capacity")
    h.array[: len(keys)] = keys
    h.count = len(keys)
    # Leaves are already valid heaps, so start at the parent of the last element
    # and move back to the root.
    for i in range(h.count // 2 - 1, -1, -1):
        percolate_down(h, i)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
