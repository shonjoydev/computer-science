"""Min-max heap (Problem 26).

Problem
-------
Design a data structure that supports ``find_min`` and ``find_max`` in O(1) and
``insert``, ``delete_min`` and ``delete_max`` in O(log n): a double-ended
priority queue.

Solutions
---------
``MinMaxHeap``
    The classic single-array design (Atkinson et al., 1986). It is a complete
    binary tree whose levels alternate between *min levels* (root, level 2, ...)
    and *max levels* (levels 1, 3, ...):

    * a node on a min level is the smallest key of its subtree;
    * a node on a max level is the largest key of its subtree.

    The minimum is the root; the maximum is the larger of the root's two
    children. ``insert`` appends the key and *pushes it up* (comparing with its
    parent and then with grandparents on levels of the same kind); a deletion
    moves the last key into the hole and *pushes it down*, comparing with
    children **and grandchildren**. All updates follow one root-to-leaf path:
    O(log n). Space O(n) with no extra pointers.
``DualMinMaxHeap``
    The alternative sketched in the chapter: a min-heap and a max-heap that hold
    the same elements. Instead of pointers between the two copies, every element
    gets an id and a set of live ids lets each heap lazily discard entries that
    were deleted through the other one: O(log n) amortised, twice the memory.
"""

from __future__ import annotations

import heapq
import itertools
from collections.abc import Iterable

__all__ = [
    "DualMinMaxHeap",
    "MinMaxHeap",
]


class MinMaxHeap:
    """A double-ended priority queue stored in one array.

    Examples:
        >>> heap = MinMaxHeap([5, 3, 9, 1, 7, 8])
        >>> heap.find_min(), heap.find_max()
        (1, 9)
        >>> heap.delete_min(), heap.delete_max()
        (1, 9)
        >>> sorted(heap.as_list())
        [3, 5, 7, 8]
        >>> heap.insert(0)
        >>> heap.find_min(), heap.find_max(), len(heap)
        (0, 8, 5)
        >>> MinMaxHeap().find_max()
        Traceback (most recent call last):
            ...
        IndexError: find_max from an empty heap
    """

    def __init__(self, items: Iterable[float] = ()) -> None:
        self._a: list[float] = []
        for item in items:
            self.insert(item)

    def __len__(self) -> int:
        return len(self._a)

    def as_list(self) -> list[float]:
        """Return a copy of the underlying array (level order)."""
        return list(self._a)

    @staticmethod
    def _is_min_level(i: int) -> bool:
        return (i + 1).bit_length() % 2 == 1  # level 0 (the root) is a min level

    def find_min(self) -> float:
        """Return the smallest key. O(1)."""
        if not self._a:
            raise IndexError("find_min from an empty heap")
        return self._a[0]

    def find_max(self) -> float:
        """Return the largest key. O(1)."""
        if not self._a:
            raise IndexError("find_max from an empty heap")
        return self._a[self._max_index()]

    def _max_index(self) -> int:
        if len(self._a) == 1:
            return 0
        if len(self._a) == 2:
            return 1
        return 1 if self._a[1] >= self._a[2] else 2

    def insert(self, key: float) -> None:
        """Add ``key``. O(log n)."""
        self._a.append(key)
        self._push_up(len(self._a) - 1)

    def delete_min(self) -> float:
        """Remove and return the smallest key. O(log n)."""
        if not self._a:
            raise IndexError("delete_min from an empty heap")
        return self._remove(0)

    def delete_max(self) -> float:
        """Remove and return the largest key. O(log n)."""
        if not self._a:
            raise IndexError("delete_max from an empty heap")
        return self._remove(self._max_index())

    def _remove(self, i: int) -> float:
        a = self._a
        removed = a[i]
        last = a.pop()
        if i < len(a):
            a[i] = last
            self._push_down(i)
        return removed

    def _push_up(self, i: int) -> None:
        a = self._a
        if i == 0:
            return
        parent = (i - 1) // 2
        if self._is_min_level(i):
            if a[i] > a[parent]:
                a[i], a[parent] = a[parent], a[i]
                self._push_up_levels(parent, larger=True)
            else:
                self._push_up_levels(i, larger=False)
        else:
            if a[i] < a[parent]:
                a[i], a[parent] = a[parent], a[i]
                self._push_up_levels(parent, larger=False)
            else:
                self._push_up_levels(i, larger=True)

    def _push_up_levels(self, i: int, larger: bool) -> None:
        """Bubble ``a[i]`` up through grandparents (max levels if ``larger``)."""
        a = self._a
        while i >= 3:
            grandparent = ((i - 1) // 2 - 1) // 2
            if (a[i] > a[grandparent]) if larger else (a[i] < a[grandparent]):
                a[i], a[grandparent] = a[grandparent], a[i]
                i = grandparent
            else:
                break

    def _push_down(self, i: int) -> None:
        on_min_level = self._is_min_level(i)
        while True:
            family = self._descendants(i)
            if not family:
                return
            pick = self._extreme_index(family, on_min_level)
            if not self._outranks(pick, i, on_min_level):
                return
            self._swap(pick, i)
            if pick < 4 * i + 3:  # a child: the subtree below is already valid
                return
            parent = (pick - 1) // 2  # a grandchild: fix it against its parent
            if self._outranks(parent, pick, on_min_level):
                self._swap(pick, parent)
            i = pick

    def _descendants(self, i: int) -> list[int]:
        """Indices of the children and grandchildren of ``i`` that exist."""
        first = 2 * i + 1
        nearby = (first, first + 1, 4 * i + 3, 4 * i + 4, 4 * i + 5, 4 * i + 6)
        return [c for c in nearby if c < len(self._a)]

    def _extreme_index(self, indices: list[int], smallest: bool) -> int:
        """Index of the smallest (or largest) key among ``indices``."""
        return (min if smallest else max)(indices, key=self._a.__getitem__)

    def _outranks(self, x: int, y: int, smallest: bool) -> bool:
        """True if ``a[x]`` belongs above ``a[y]`` (smaller on min levels, larger on max)."""
        return self._a[x] < self._a[y] if smallest else self._a[x] > self._a[y]

    def _swap(self, x: int, y: int) -> None:
        self._a[x], self._a[y] = self._a[y], self._a[x]


class DualMinMaxHeap:
    """A double-ended priority queue backed by a min-heap and a max-heap.

    Examples:
        >>> heap = DualMinMaxHeap()
        >>> for value in (5, 1, 9, 3):
        ...     heap.insert(value)
        >>> heap.find_min(), heap.find_max(), len(heap)
        (1, 9, 4)
        >>> heap.delete_min(), heap.delete_max(), len(heap)
        (1, 9, 2)
        >>> heap.find_min(), heap.find_max()
        (3, 5)
    """

    def __init__(self) -> None:
        self._min_heap: list[tuple[float, int]] = []  # (value, id)
        self._max_heap: list[tuple[float, int]] = []  # (-value, id)
        self._live: set[int] = set()
        self._ids = itertools.count()

    def __len__(self) -> int:
        return len(self._live)

    def insert(self, value: float) -> None:
        """Add ``value``. O(log n)."""
        uid = next(self._ids)
        heapq.heappush(self._min_heap, (value, uid))
        heapq.heappush(self._max_heap, (-value, uid))
        self._live.add(uid)

    def _discard_dead(self, heap: list[tuple[float, int]]) -> None:
        """Pop entries from the top of ``heap`` that were deleted via the other heap."""
        while heap and heap[0][1] not in self._live:
            heapq.heappop(heap)

    def find_min(self) -> float:
        """Return the smallest value without removing it.

        Raises:
            IndexError: If the structure is empty.
        """
        self._discard_dead(self._min_heap)
        if not self._min_heap:
            raise IndexError("find_min from empty heap")
        return self._min_heap[0][0]

    def find_max(self) -> float:
        """Return the largest value without removing it.

        Raises:
            IndexError: If the structure is empty.
        """
        self._discard_dead(self._max_heap)
        if not self._max_heap:
            raise IndexError("find_max from empty heap")
        return -self._max_heap[0][0]

    def delete_min(self) -> float:
        """Remove and return the smallest value. O(log n) amortized.

        Raises:
            IndexError: If the structure is empty.
        """
        self._discard_dead(self._min_heap)
        if not self._min_heap:
            raise IndexError("delete_min from empty heap")
        value, uid = heapq.heappop(self._min_heap)
        self._live.discard(uid)
        return value

    def delete_max(self) -> float:
        """Remove and return the largest value. O(log n) amortized.

        Raises:
            IndexError: If the structure is empty.
        """
        self._discard_dead(self._max_heap)
        if not self._max_heap:
            raise IndexError("delete_max from empty heap")
        negated, uid = heapq.heappop(self._max_heap)
        self._live.discard(uid)
        return -negated


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
