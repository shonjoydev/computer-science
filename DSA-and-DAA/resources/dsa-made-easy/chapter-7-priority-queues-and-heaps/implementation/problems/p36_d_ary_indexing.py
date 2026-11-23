"""Representation of a d-ary heap (Problem 36).

Problem
-------
In a ``d``-ary heap every node has up to ``d`` children. Give the parent and
child index formulas when the heap is stored in a 0-based array.

Solution
--------
For the element at index ``i``::

    parent(i)   = (i - 1) // d
    child(i, j) = d * i + j          (1 <= j <= d)

(``d = 2`` gives the binary heap formulas ``(i - 1) // 2``, ``2i + 1``, ``2i + 2``.)
A ``d``-ary heap of ``n`` elements has height ``log_d n``: insertion (percolate up)
is cheaper, O(log_d n), while removal costs O(d * log_d n) because a node is
compared with up to ``d`` children. With ``d`` around 4 the shallower tree is
often faster in practice because of better cache behaviour.

``parent_index`` and ``child_index`` implement the formulas. ``DAryHeap`` is a
complete heap built on them (max-heap by default).
"""

from __future__ import annotations

from collections.abc import Iterable

__all__ = [
    "DAryHeap",
    "child_index",
    "parent_index",
]


def _check_arity(d: int) -> None:
    if d < 2:
        raise ValueError("d must be at least 2")


def parent_index(i: int, d: int) -> int:
    """Return the index of the parent of element ``i`` in a d-ary heap.

    Raises:
        ValueError: If ``d < 2`` or ``i`` is not positive (the root has no parent).

    Examples:
        >>> parent_index(7, 3), parent_index(1, 3)
        (2, 0)
    """
    _check_arity(d)
    if i <= 0:
        raise ValueError("the root has no parent")
    return (i - 1) // d


def child_index(i: int, j: int, d: int) -> int:
    """Return the index of the ``j``-th child (``1 <= j <= d``) of element ``i``.

    The index may lie past the end of a heap that is not full.

    Raises:
        ValueError: If ``d < 2``, ``i`` is negative, or ``j`` is not in ``1..d``.

    Examples:
        >>> child_index(2, 1, 3), child_index(2, 3, 3)
        (7, 9)
    """
    _check_arity(d)
    if i < 0:
        raise ValueError("index must be non-negative")
    if not 1 <= j <= d:
        raise ValueError(f"j must be between 1 and {d}")
    return d * i + j


class DAryHeap:
    """A ``d``-ary heap of numbers.

    Examples:
        >>> heap = DAryHeap([9, 5, 6, 8, 3, 1], d=3)
        >>> heap.as_list()
        [9, 5, 6, 8, 3, 1]
        >>> for value in (7, 2, 10, 4):
        ...     heap.insert(value)
        >>> heap.as_list()
        [10, 7, 9, 8, 3, 1, 5, 2, 6, 4]
        >>> [heap.pop() for _ in range(4)]
        [10, 9, 8, 7]
        >>> low = DAryHeap([5, 2, 8], d=4, max_heap=False)
        >>> low.pop(), low.peek()
        (2, 5)
    """

    def __init__(self, items: Iterable[float] = (), d: int = 3, *, max_heap: bool = True) -> None:
        _check_arity(d)
        self._d = d
        self._max_heap = max_heap
        self._a: list[float] = []
        for item in items:
            self.insert(item)

    def __len__(self) -> int:
        return len(self._a)

    def as_list(self) -> list[float]:
        """Return a copy of the array."""
        return list(self._a)

    def _first(self, a: float, b: float) -> bool:
        return a > b if self._max_heap else a < b

    def peek(self) -> float:
        """Return the top key. O(1)."""
        if not self._a:
            raise IndexError("peek at an empty heap")
        return self._a[0]

    def insert(self, value: float) -> None:
        """Add ``value`` and percolate it up. O(log_d n)."""
        a = self._a
        a.append(value)
        i = len(a) - 1
        while i > 0 and self._first(a[i], a[parent_index(i, self._d)]):
            p = parent_index(i, self._d)
            a[i], a[p] = a[p], a[i]
            i = p

    def pop(self) -> float:
        """Remove and return the top key, percolating the last key down. O(d log_d n)."""
        a = self._a
        if not a:
            raise IndexError("pop from an empty heap")
        top = a[0]
        last = a.pop()
        if a:
            a[0] = last
            i = 0
            while True:
                children = range(self._d * i + 1, min(self._d * i + self._d, len(a) - 1) + 1)
                best = i
                for c in children:
                    if self._first(a[c], a[best]):
                        best = c
                if best == i:
                    break
                a[i], a[best] = a[best], a[i]
                i = best
        return top


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
