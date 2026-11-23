"""Insertion sequence in a 3-ary max-heap (Problem 34).

Problem
-------
Starting from the 3-ary max-heap ``[9, 5, 6, 8, 3, 1]``, insert 7, 2, 10 and 4 in
this order and give the resulting array.

Solution
--------
``insert_d_ary_max_heap``
    Append the value at the end and percolate it up: while it exceeds its parent,
    swap them. In a ``d``-ary heap the parent of index ``i`` is ``(i - 1) // d``.
    Insertion costs O(log_d n). The sequence gives (7 swaps with 5; 2 stays;
    10 swaps with 6, then with 9; 4 stays)::

        [10, 7, 9, 8, 3, 1, 5, 2, 6, 4]
"""

from __future__ import annotations

from collections.abc import Sequence

__all__ = [
    "insert_d_ary_max_heap",
    "is_d_ary_max_heap",
]


def _check_arity(d: int) -> None:
    if d < 2:
        raise ValueError("d must be at least 2")


def insert_d_ary_max_heap(heap: list[float], value: float, d: int = 3) -> None:
    """Insert ``value`` into a d-ary max-heap, in place. O(log_d n).

    Raises:
        ValueError: If ``d < 2``.

    Examples:
        >>> heap = [9, 5, 6, 8, 3, 1]
        >>> for value in (7, 2, 10, 4):
        ...     insert_d_ary_max_heap(heap, value, d=3)
        >>> heap
        [10, 7, 9, 8, 3, 1, 5, 2, 6, 4]
    """
    _check_arity(d)
    heap.append(value)
    i = len(heap) - 1
    while i > 0:
        parent = (i - 1) // d
        if heap[i] <= heap[parent]:
            break
        heap[i], heap[parent] = heap[parent], heap[i]
        i = parent


def is_d_ary_max_heap(heap: Sequence[float], d: int) -> bool:
    """Return ``True`` if every element is at most as large as its parent.

    Examples:
        >>> is_d_ary_max_heap([10, 7, 9, 8, 3, 1, 5, 2, 6, 4], 3)
        True
        >>> is_d_ary_max_heap([1, 2, 3], 3)
        False
    """
    _check_arity(d)
    return all(heap[(i - 1) // d] >= heap[i] for i in range(1, len(heap)))


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
