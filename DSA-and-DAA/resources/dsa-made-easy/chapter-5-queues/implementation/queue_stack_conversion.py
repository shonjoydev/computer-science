"""Simulating a queue with stacks and a stack with queues.

Problems
--------
1. Implement a FIFO queue using only two stacks.
2. Implement a LIFO stack using only two queues.

Solutions
---------
``QueueUsingTwoStacks``
    Enqueued items are pushed onto an *inbox* stack. When a dequeue finds the
    *outbox* stack empty, every item is moved from the inbox to the outbox,
    which reverses their order so the oldest item ends up on top. Each item
    moves at most once, so ``enqueue`` is O(1) and ``dequeue`` is O(1)
    amortized.
``StackUsingTwoQueues``
    Items are always enqueued on the *active* queue. To pop, all but the
    newest item are moved to the *spare* queue, the newest item is dequeued
    and returned, and the two queues swap roles. ``push`` is O(1) and ``pop``
    is O(n).
"""

from __future__ import annotations

from collections import deque
from typing import Generic, TypeVar

__all__ = ["QueueUsingTwoStacks", "StackUsingTwoQueues"]

T = TypeVar("T")


class QueueUsingTwoStacks(Generic[T]):
    """FIFO queue built from two LIFO stacks.

    Examples:
        >>> queue = QueueUsingTwoStacks()
        >>> queue.enqueue(10)
        >>> queue.enqueue(20)
        >>> queue.dequeue()
        10
        >>> queue.enqueue(30)
        >>> queue.dequeue(), queue.dequeue()
        (20, 30)
    """

    def __init__(self) -> None:
        self._inbox: list[T] = []
        self._outbox: list[T] = []

    def enqueue(self, item: T) -> None:
        """Add ``item`` to the back of the queue."""
        self._inbox.append(item)

    def dequeue(self) -> T:
        """Remove and return the item at the front of the queue.

        Raises:
            IndexError: If the queue is empty.
        """
        if not self._outbox:
            while self._inbox:
                self._outbox.append(self._inbox.pop())
        if not self._outbox:
            raise IndexError("dequeue from empty queue")
        return self._outbox.pop()

    def __len__(self) -> int:
        return len(self._inbox) + len(self._outbox)


class StackUsingTwoQueues(Generic[T]):
    """LIFO stack built from two FIFO queues.

    Examples:
        >>> stack = StackUsingTwoQueues()
        >>> stack.push(5)
        >>> stack.push(10)
        >>> stack.pop()
        10
        >>> stack.push(15)
        >>> stack.pop(), stack.pop()
        (15, 5)
    """

    def __init__(self) -> None:
        self._active: deque[T] = deque()
        self._spare: deque[T] = deque()

    def push(self, item: T) -> None:
        """Place ``item`` on top of the stack."""
        self._active.append(item)

    def pop(self) -> T:
        """Remove and return the top item.

        Raises:
            IndexError: If the stack is empty.
        """
        if not self._active:
            raise IndexError("pop from empty stack")
        while len(self._active) > 1:
            self._spare.append(self._active.popleft())
        item = self._active.popleft()
        self._active, self._spare = self._spare, self._active
        return item

    def __len__(self) -> int:
        return len(self._active)


if __name__ == "__main__":
    import doctest

    failed, _ = doctest.testmod()
    raise SystemExit(1 if failed else 0)
