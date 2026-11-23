"""A priority queue that withdraws the middle priority first (Problem 31).

Problem
-------
Design a priority queue whose "withdraw" operation removes the item of the *middle*
priority (the median) instead of the minimum or maximum. When the number of items
is even, the lower of the two middle items is withdrawn.

Solution
--------
``MiddlePriorityQueue``
    The two-heap structure of Problem 27: a max-heap with the lower half (its root
    is the lower median) and a min-heap with the upper half, with sizes kept
    equal (or one larger in the lower heap). ``withdraw_middle`` pops the root of
    the lower heap and rebalances; ``insert`` works as in Problem 27. Both are
    O(log n).
"""

from __future__ import annotations

import heapq

__all__ = [
    "MiddlePriorityQueue",
]


class _TwoHeaps:
    """A max-heap of the lower half and a min-heap of the upper half, kept balanced."""

    def __init__(self) -> None:
        self._lower: list[float] = []  # negated values: a max-heap
        self._upper: list[float] = []  # a min-heap

    def __len__(self) -> int:
        return len(self._lower) + len(self._upper)

    def insert(self, value: float) -> None:
        """Add ``value``. O(log n)."""
        if not self._lower or value <= -self._lower[0]:
            heapq.heappush(self._lower, -value)
        else:
            heapq.heappush(self._upper, value)
        self._rebalance()

    def _rebalance(self) -> None:
        if len(self._lower) > len(self._upper) + 1:
            heapq.heappush(self._upper, -heapq.heappop(self._lower))
        elif len(self._upper) > len(self._lower):
            heapq.heappush(self._lower, -heapq.heappop(self._upper))


class MiddlePriorityQueue(_TwoHeaps):
    """A priority queue that withdraws the middle (lower median) priority first.

    Examples:
        >>> queue = MiddlePriorityQueue()
        >>> for priority in (10, 40, 20, 30):
        ...     queue.insert(priority)
        >>> queue.withdraw_middle(), queue.withdraw_middle(), len(queue)
        (20, 30, 2)
    """

    def withdraw_middle(self) -> float:
        """Remove and return the middle value (the lower median). O(log n).

        Raises:
            IndexError: If the queue is empty.
        """
        if not self._lower:
            raise IndexError("withdraw from empty queue")
        value = -heapq.heappop(self._lower)
        self._rebalance()
        return value


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
