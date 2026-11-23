"""Merge two binary max-heaps (Problems 12, 13, 14 and 32).

Problem
-------
Merge two max-heaps ``A`` and ``B`` of sizes ``m`` and ``n`` into one max-heap.
Problem 32 generalises this to *mergeable heaps*: priority queues with an
efficient ``Union(H1, H2)``.

Solutions
---------
``naive_merge_max_heaps`` (Problem 12)
    Insert every element of both heaps into a new heap, one by one.
    O((m + n) log(m + n)); the inputs are left unchanged.
``efficient_merge_max_heaps`` (Problem 13)
    Concatenate the two arrays and run ``BuildHeap`` (percolate down every
    internal node, from the last one to the root). O(m + n).
``BinomialHeap`` (Problems 14 and 32)
    An array-based heap needs Theta(m + n) to merge. A **binomial heap** is a
    list of binomial trees, at most one per degree ``k``; a tree of degree ``k``
    has exactly ``2**k`` nodes, so a heap with ``n`` elements has one tree for
    every 1 bit of ``n``, just like a binary number. Merging two heaps is *binary
    addition*: add the tree lists degree by degree, joining two trees of equal
    degree into one tree of the next degree (the larger root becomes a child of
    the smaller one for a min-heap, and the reverse for a max-heap). Hence
    ``merge`` is O(log n), ``insert`` is a merge with a one-node heap (O(log n)
    worst case, O(1) amortised), and ``pop`` removes the best root and merges
    its children back, O(log n). ``peek`` scans the O(log n) roots.

    ==============  ===========  =============  =================
    Operation       Binary heap  Binomial heap  Fibonacci heap
    ==============  ===========  =============  =================
    find top        O(1)         O(log n)       O(1)
    insert          O(log n)     O(log n)       O(1) amortised
    delete top      O(log n)     O(log n)       O(log n) amortised
    decrease-key    O(log n)     O(log n)       O(1) amortised
    union (merge)   O(n)         O(log n)       O(1)
    ==============  ===========  =============  =================

    ``UNION_COMPLEXITY`` records the union row.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from typing import Any, Final, Generic, Protocol, TypeVar

__all__ = [
    "UNION_COMPLEXITY",
    "BinomialHeap",
    "efficient_merge_max_heaps",
    "naive_merge_max_heaps",
]


class _SupportsLessThan(Protocol):
    def __lt__(self, other: Any) -> bool: ...


T = TypeVar("T", bound=_SupportsLessThan)


UNION_COMPLEXITY: Final = {
    "Binary Heap": "O(m + n)",
    "Binomial Heap": "O(log(m + n))",
    "Fibonacci Heap": "O(1) amortized",
}


def _percolate_up(heap: list[T], i: int) -> None:
    item = heap[i]
    while i > 0 and heap[(i - 1) // 2] < item:
        heap[i] = heap[(i - 1) // 2]
        i = (i - 1) // 2
    heap[i] = item


def _percolate_down(heap: list[T], i: int) -> None:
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


def naive_merge_max_heaps(a: Sequence[T], b: Sequence[T]) -> list[T]:
    """Merge two max-heaps by inserting every element into a new heap.

    Examples:
        >>> naive_merge_max_heaps([9, 5, 7], [8, 2])
        [9, 8, 7, 5, 2]
    """
    merged: list[T] = []
    for item in (*a, *b):
        merged.append(item)
        _percolate_up(merged, len(merged) - 1)
    return merged


def efficient_merge_max_heaps(a: Sequence[T], b: Sequence[T]) -> list[T]:
    """Merge two max-heaps in linear time by concatenating and building a heap.

    Examples:
        >>> efficient_merge_max_heaps([9, 5, 7], [8, 2])
        [9, 8, 7, 5, 2]
    """
    merged = [*a, *b]
    for i in range(len(merged) // 2 - 1, -1, -1):
        _percolate_down(merged, i)
    return merged


class _Tree(Generic[T]):
    """A binomial tree: ``children[d]`` is the child that is the root of a tree of degree ``d``."""

    __slots__ = ("children", "key")

    def __init__(self, key: T) -> None:
        self.key = key
        self.children: list[_Tree[T]] = []


class BinomialHeap(Generic[T]):
    """A mergeable priority queue (max-heap by default) with O(log n) union.

    Examples:
        >>> a = BinomialHeap([5, 1, 9])
        >>> b = BinomialHeap([7, 3, 8, 2])
        >>> a.merge(b)               # b is emptied
        >>> len(a), len(b), a.peek()
        (7, 0, 9)
        >>> [a.pop() for _ in range(len(a))]
        [9, 8, 7, 5, 3, 2, 1]
        >>> low = BinomialHeap([4, 2, 6], max_heap=False)
        >>> low.insert(1)
        >>> low.pop(), low.peek()
        (1, 2)
        >>> BinomialHeap().pop()
        Traceback (most recent call last):
            ...
        IndexError: pop from an empty heap
    """

    def __init__(self, items: Iterable[T] = (), *, max_heap: bool = True) -> None:
        self._max_heap = max_heap
        self._trees: list[_Tree[T] | None] = []
        self._size = 0
        for item in items:
            self.insert(item)

    def __len__(self) -> int:
        return self._size

    def _first(self, a: T, b: T) -> bool:
        return a > b if self._max_heap else a < b

    def _link(self, a: _Tree[T], b: _Tree[T]) -> _Tree[T]:
        """Join two trees of equal degree; the better root stays on top."""
        if self._first(b.key, a.key):
            a, b = b, a
        a.children.append(b)
        return a

    def _union(self, a: list[_Tree[T] | None], b: list[_Tree[T] | None]) -> list[_Tree[T] | None]:
        """Add two tree lists like binary numbers (the carry is a tree)."""
        result: list[_Tree[T] | None] = []
        carry: _Tree[T] | None = None
        for degree in range(max(len(a), len(b)) + 1):
            present = [
                tree
                for tree in (
                    a[degree] if degree < len(a) else None,
                    b[degree] if degree < len(b) else None,
                    carry,
                )
                if tree is not None
            ]
            carry = None
            if len(present) == 1:
                result.append(present[0])
            elif len(present) == 2:
                result.append(None)
                carry = self._link(present[0], present[1])
            elif len(present) == 3:
                result.append(present[0])
                carry = self._link(present[1], present[2])
            else:
                result.append(None)
        while result and result[-1] is None:
            result.pop()
        return result

    def insert(self, key: T) -> None:
        """Add ``key``. O(log n) worst case, O(1) amortised."""
        self._trees = self._union(self._trees, [_Tree(key)])
        self._size += 1

    def merge(self, other: BinomialHeap[T]) -> None:
        """Move every element of ``other`` into this heap (``other`` becomes empty). O(log n).

        Raises:
            ValueError: If the two heaps do not use the same ordering.
        """
        if other._max_heap != self._max_heap:
            raise ValueError("cannot merge a min-heap with a max-heap")
        self._trees = self._union(self._trees, other._trees)
        self._size += other._size
        other._trees, other._size = [], 0

    def _best_degree(self) -> int:
        best = -1
        for degree, tree in enumerate(self._trees):
            if tree is not None and (best < 0 or self._first(tree.key, self._trees[best].key)):
                best = degree
        return best

    def peek(self) -> T:
        """Return the top key (maximum or minimum) without removing it. O(log n).

        Raises:
            IndexError: If the heap is empty.
        """
        if not self._size:
            raise IndexError("peek at an empty heap")
        return self._trees[self._best_degree()].key

    def pop(self) -> T:
        """Remove and return the top key. O(log n).

        Raises:
            IndexError: If the heap is empty.
        """
        if not self._size:
            raise IndexError("pop from an empty heap")
        degree = self._best_degree()
        tree = self._trees[degree]
        self._trees[degree] = None
        self._trees = self._union(self._trees, list(tree.children))
        self._size -= 1
        return tree.key


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
