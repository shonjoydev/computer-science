"""Median of a stream of integers (Problem 84).

Problem
-------
Numbers arrive one at a time. After each arrival report the median of all numbers
so far: the middle value of the sorted numbers, or the average of the two middle
values when their count is even.

Solutions
---------
``MedianTree``
    A balanced BST (AVL) whose nodes also store their subtree size. The median
    is the element of rank ``(n + 1) // 2`` (and ``n // 2 + 1``), found by
    descending with the sizes. Insertion is O(log n) thanks to the AVL
    rotations (a plain BST would degrade to O(n) on sorted input) and finding
    the median is O(log n). Duplicates are allowed.
``MedianHeaps``
    The usual best solution (see the Priority Queues and Heaps chapter): a max
    heap with the smaller half and a min heap with the larger half, kept equal
    in size (the max heap may hold one more). Insertion is O(log n) and the
    median is O(1).
"""

from __future__ import annotations

import heapq
from dataclasses import dataclass

__all__ = [
    "MedianHeaps",
    "MedianTree",
]


@dataclass(eq=False, slots=True)
class _Node:
    data: int
    left: _Node | None = None
    right: _Node | None = None
    height: int = 1
    size: int = 1


def _height(node: _Node | None) -> int:
    return node.height if node is not None else 0


def _size(node: _Node | None) -> int:
    return node.size if node is not None else 0


def _update(node: _Node) -> None:
    node.height = 1 + max(_height(node.left), _height(node.right))
    node.size = 1 + _size(node.left) + _size(node.right)


def _rotate_right(node: _Node) -> _Node:
    pivot = node.left
    node.left, pivot.right = pivot.right, node
    _update(node)
    _update(pivot)
    return pivot


def _rotate_left(node: _Node) -> _Node:
    pivot = node.right
    node.right, pivot.left = pivot.left, node
    _update(node)
    _update(pivot)
    return pivot


def _insert(node: _Node | None, value: int) -> _Node:
    if node is None:
        return _Node(value)
    if value < node.data:
        node.left = _insert(node.left, value)
    else:
        node.right = _insert(node.right, value)
    _update(node)
    balance = _height(node.left) - _height(node.right)
    if balance > 1:
        if _height(node.left.left) < _height(node.left.right):
            node.left = _rotate_left(node.left)
        return _rotate_right(node)
    if balance < -1:
        if _height(node.right.right) < _height(node.right.left):
            node.right = _rotate_right(node.right)
        return _rotate_left(node)
    return node


class MedianTree:
    """Running median backed by a size-augmented AVL tree.

    Examples:
        >>> tree = MedianTree()
        >>> medians = []
        >>> for value in (5, 15, 1, 3, 8):
        ...     tree.add(value)
        ...     medians.append(tree.median())
        >>> medians
        [5, 10.0, 5, 4.0, 5]
        >>> len(tree), tree.height
        (5, 3)
    """

    def __init__(self) -> None:
        self._root: _Node | None = None

    def __len__(self) -> int:
        return _size(self._root)

    @property
    def height(self) -> int:
        """Height of the underlying AVL tree in nodes."""
        return _height(self._root)

    def add(self, value: int) -> None:
        """Insert ``value`` in O(log n)."""
        self._root = _insert(self._root, value)

    def _kth(self, k: int) -> int:
        """Return the k-th smallest value (1-based) in O(log n)."""
        node = self._root
        while node is not None:
            left = _size(node.left)
            if k <= left:
                node = node.left
            elif k == left + 1:
                return node.data
            else:
                k -= left + 1
                node = node.right
        raise IndexError("rank out of range")

    def median(self) -> float:
        """Return the median in O(log n).

        Raises:
            ValueError: If no number has been added yet.
        """
        n = len(self)
        if n == 0:
            raise ValueError("median of an empty stream")
        if n % 2:
            return self._kth((n + 1) // 2)
        return (self._kth(n // 2) + self._kth(n // 2 + 1)) / 2


class MedianHeaps:
    """Running median backed by a max heap and a min heap.

    Examples:
        >>> heaps = MedianHeaps()
        >>> medians = []
        >>> for value in (5, 15, 1, 3, 8):
        ...     heaps.add(value)
        ...     medians.append(heaps.median())
        >>> medians
        [5, 10.0, 5, 4.0, 5]
        >>> MedianHeaps().median()
        Traceback (most recent call last):
            ...
        ValueError: median of an empty stream
    """

    def __init__(self) -> None:
        self._low: list[int] = []  # max heap (values negated): the smaller half
        self._high: list[int] = []  # min heap: the larger half

    def __len__(self) -> int:
        return len(self._low) + len(self._high)

    def add(self, value: int) -> None:
        """Insert ``value`` in O(log n)."""
        if self._low and value > -self._low[0]:
            heapq.heappush(self._high, value)
        else:
            heapq.heappush(self._low, -value)
        if len(self._low) > len(self._high) + 1:
            heapq.heappush(self._high, -heapq.heappop(self._low))
        elif len(self._high) > len(self._low):
            heapq.heappush(self._low, -heapq.heappop(self._high))

    def median(self) -> float:
        """Return the median in O(1).

        Raises:
            ValueError: If no number has been added yet.
        """
        if not self._low:
            raise ValueError("median of an empty stream")
        if len(self._low) > len(self._high):
            return -self._low[0]
        return (-self._low[0] + self._high[0]) / 2


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
