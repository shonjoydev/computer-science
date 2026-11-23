"""Implement a stack with a heap (Problem 19).

Problem
-------
Implement the stack operations ``push`` and ``pop`` (LIFO order) on top of a
priority queue.

Solution
--------
``StackWithHeap``
    A min-heap whose key is a priority counter that **decreases** with every
    push (0, -1, -2, ...). The most recent push therefore has the smallest key
    and is removed first by ``DeleteMin``. Both operations are O(log n); a
    dedicated array stack does them in O(1), so this is an exercise in how
    flexible a priority queue is, not a practical stack.
"""

from __future__ import annotations

import heapq
from dataclasses import dataclass, field
from typing import Generic, TypeVar

__all__ = [
    "StackWithHeap",
]


T = TypeVar("T")


@dataclass(order=True)
class _Entry(Generic[T]):
    """A heap entry ordered only by its priority."""

    priority: int
    data: T = field(compare=False)


class StackWithHeap(Generic[T]):
    """A LIFO stack built on a min-heap with decreasing priorities.

    Examples:
        >>> stack = StackWithHeap()
        >>> stack.push("a")
        >>> stack.push("b")
        >>> stack.pop(), stack.pop(), len(stack)
        ('b', 'a', 0)
    """

    def __init__(self) -> None:
        self._priority = 0
        self._heap: list[_Entry[T]] = []

    def __len__(self) -> int:
        return len(self._heap)

    def push(self, data: T) -> None:
        """Place ``data`` on top of the stack. O(log n)."""
        heapq.heappush(self._heap, _Entry(self._priority, data))
        self._priority -= 1  # later pushes get smaller keys

    def pop(self) -> T:
        """Remove and return the top item. O(log n).

        Raises:
            IndexError: If the stack is empty.
        """
        if not self._heap:
            raise IndexError("pop from empty stack")
        return heapq.heappop(self._heap).data


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
