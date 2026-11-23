"""Implement a queue with a heap (Problem 20).

Problem
-------
Implement the queue operations ``enqueue`` and ``dequeue`` (FIFO order) on top of
a priority queue.

Solution
--------
``QueueWithHeap``
    A min-heap whose key is a priority counter that **increases** with every
    enqueue (0, 1, 2, ...). The oldest item has the smallest key and is removed
    first by ``DeleteMin``. Both operations are O(log n); a circular buffer does
    them in O(1).
"""

from __future__ import annotations

import heapq
from dataclasses import dataclass, field
from typing import Generic, TypeVar

__all__ = [
    "QueueWithHeap",
]


T = TypeVar("T")


@dataclass(order=True)
class _Entry(Generic[T]):
    """A heap entry ordered only by its priority."""

    priority: int
    data: T = field(compare=False)


class QueueWithHeap(Generic[T]):
    """A FIFO queue built on a min-heap with increasing priorities.

    Examples:
        >>> queue = QueueWithHeap()
        >>> queue.enqueue("a")
        >>> queue.enqueue("b")
        >>> queue.dequeue(), queue.dequeue(), len(queue)
        ('a', 'b', 0)
    """

    def __init__(self) -> None:
        self._priority = 0
        self._heap: list[_Entry[T]] = []

    def __len__(self) -> int:
        return len(self._heap)

    def enqueue(self, data: T) -> None:
        """Add ``data`` at the rear of the queue. O(log n)."""
        heapq.heappush(self._heap, _Entry(self._priority, data))
        self._priority += 1  # later arrivals get larger keys

    def dequeue(self) -> T:
        """Remove and return the front item. O(log n).

        Raises:
            IndexError: If the queue is empty.
        """
        if not self._heap:
            raise IndexError("dequeue from empty queue")
        return heapq.heappop(self._heap).data


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
